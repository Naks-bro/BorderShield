"""Deterministic tracked-observation scenarios, explicitly bypassing the detector."""
import json
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter
from uuid import uuid4

from .assessment import IntrusionEngine
from .geometry import Zone
from .records import Frame, Track, utc_now
from .storage import EventRepository, EvidenceManager
from .vision import AnnotatedVideo, annotate


@dataclass(frozen=True)
class Scenario:
    name: str
    description: str
    true_entries: tuple[float, ...]
    policy_alerts: tuple[float, ...]
    recovered_alerts: tuple[float, ...] | None = None


SCENARIOS = (
    Scenario("entry", "Visible outside-to-inside crossing", (1.0,), (1.0,)),
    Scenario("outside_only", "Person walks near the boundary without entering", (), ()),
    Scenario("initial_inside", "Person is already inside at the first observation", (), ()),
    Scenario("boundary_jitter", "Alternating positions within the boundary uncertainty margin", (), ()),
    Scenario("reentry", "Person enters, exits, then enters again", (1.0, 3.0), (1.0, 3.0)),
    Scenario("brief_gap", "Crossing at 1.2s during a 0.5s observation gap", (1.2,), (1.5,)),
    Scenario("long_gap", "Crossing at 1.5s during a gap exceeding membership expiry", (1.5,), (), (2.6,)),
    Scenario("id_switch", "The same actor receives a new track ID at crossing", (1.0,), ()),
    Scenario("multiple_people", "One crossing person and one person remaining outside", (1.0,), (1.0,)),
    Scenario("continuous_id_switch", "Smooth movement through the boundary with an ID switch", (2.1,), (), (2.1,)),
    Scenario("visible_neighbor", "New inside track must not steal a still-visible outside track", (), ()),
    Scenario("ambiguous_handoff", "Two moving outside tracks are plausible predecessors; do not guess", (1.0,), ()),
    Scenario("size_mismatch", "Nearby new track has incompatible box dimensions", (), ()),
    Scenario("stationary_predecessor", "No motion evidence links a stationary lost track to a new person", (), ()),
)


def observations(name: str, index: int, width: int, height: int) -> list[Track]:
    tid = 1
    if name in {"entry", "multiple_people"}:
        x = .3 if index < 10 else .7
    elif name == "outside_only":
        x = .2 + .25 * index / 39
    elif name == "initial_inside":
        x = .7
    elif name == "boundary_jitter":
        x = (.499 if index % 2 == 0 else .501) if 10 <= index < 30 else .3
    elif name == "reentry":
        x = (.3, .7, .3, .7)[index // 10]
    elif name == "brief_gap":
        if 10 <= index < 15:
            return []
        x = .3 if index < 10 else .7
    elif name == "long_gap":
        if 5 <= index < 25:
            return []
        x = .3 if index < 5 else .7
    elif name == "id_switch":
        x, tid = (.3, 1) if index < 10 else (.7, 2)
    elif name == "continuous_id_switch":
        x, tid = .3 + .01 * index, 1 if index < 20 else 2
    elif name == "visible_neighbor":
        x = .3 + .01 * min(index, 19)
    elif name in {"ambiguous_handoff", "size_mismatch"}:
        x, tid = (.39 + .01 * index, 1) if index < 10 else (.52, 3)
    elif name == "stationary_predecessor":
        x, tid = (.48, 1) if index < 10 else (.52, 2)
    else:
        raise ValueError(f"Unknown scenario: {name}")

    def track(identifier, position):
        return Track(identifier, .9, (position * width - 12, .4 * height,
                                      position * width + 12, .6 * height))
    result = [track(tid, x)]
    if name == "multiple_people":
        result.append(track(2, .2))
    if name == "visible_neighbor" and index >= 20:
        result.append(track(2, .52))
    if name == "ambiguous_handoff" and index < 10:
        result.append(track(2, .37 + .01 * index))
    if name == "size_mismatch" and index >= 10:
        result = [Track(tid, .9, (x * width - 48, .4 * height, x * width + 48, .6 * height))]
    return result


def score_events(truth: list[float], alerts: list[float], window: float = .5) -> dict:
    """Match each alarm once to a preceding entry within the fixed detection window."""
    if window < 0:
        raise ValueError("Matching window cannot be negative")
    unmatched = sorted(truth)
    delays = []
    for alert in sorted(alerts):
        candidates = [(alert - entry, index) for index, entry in enumerate(unmatched)
                      if -1e-9 <= alert - entry <= window + 1e-9]
        if candidates:
            delay, index = min(candidates)
            delays.append(max(0.0, delay))
            unmatched.pop(index)
    tp, fp, fn = len(delays), len(alerts) - len(delays), len(unmatched)
    return {"true_positives": tp, "false_positives": fp, "false_negatives": fn,
            "precision": tp / (tp + fp) if tp + fp else None,
            "recall": tp / (tp + fn) if tp + fn else None,
            "alert_delays_seconds": delays}


def run_simulation(output_dir: str | None = None, recovery_seconds: float = 3.0) -> dict:
    import cv2
    import numpy as np

    root = Path(output_dir) if output_dir else Path("data/simulations") / str(uuid4())
    root = root.resolve()
    root.mkdir(parents=True, exist_ok=False)  # Never overwrite a previous experiment.
    repository = EventRepository(root)
    evidence = EvidenceManager(repository)
    zone = Zone(((.5, .1), (.9, .1), (.9, .9), (.5, .9)))
    zone.save(root / "zone.json")
    width, height, fps, frames = 640, 480, 10, 40
    results = []
    totals = {"true_positives": 0, "false_positives": 0, "false_negatives": 0}
    all_delays = []
    late_matches = 0
    assessment_seconds = 0.0
    for scenario in SCENARIOS:
        expected = list(scenario.recovered_alerts if recovery_seconds > 0 and scenario.recovered_alerts is not None
                        else scenario.policy_alerts)
        session_id = str(uuid4())
        session_dir = root / "sessions" / session_id
        session_dir.mkdir(parents=True)
        repository.create_session(session_id, {
            "source": "synthetic tracked observations", "detector_bypassed": True,
            "scenario": scenario.name, "zone": zone.to_dict(),
            "true_entry_times": scenario.true_entries,
            "expected_policy_alert_times": expected,
            "fps": fps, "frames": frames,
            "boundary_margin": .005, "track_expiry": 1.0, "recovery_seconds": recovery_seconds,
        })
        engine = IntrusionEngine(session_id, zone, recovery_seconds=recovery_seconds)
        alert_times = []
        canvas = np.zeros((height, width, 3), np.uint8)
        writer = AnnotatedVideo(session_dir / "annotated.mp4", fps, canvas)
        try:
            for index in range(frames):
                image = np.full_like(canvas, (40, 45, 50))
                tracks = observations(scenario.name, index, width, height)
                for track in tracks:
                    x1, y1, x2, y2 = map(round, track.box)
                    cv2.rectangle(image, (x1, y1), (x2, y2), (140, 95, 50), -1)
                frame = Frame(index, index / fps, utc_now(), image)
                started = perf_counter()
                events = engine.update(frame, tracks)
                assessment_seconds += perf_counter() - started
                rendered = annotate(image, tracks, zone, events)
                cv2.putText(rendered, "SIMULATED TRACKS - NO YOLO / BYTETRACK", (8, height - 38),
                            cv2.FONT_HERSHEY_SIMPLEX, .5, (240, 240, 240), 1)
                cv2.putText(rendered, f"{scenario.name} | t={frame.source_time:.1f}s | alerts={len(alert_times) + len(events)}",
                            (8, height - 14), cv2.FONT_HERSHEY_SIMPLEX, .5, (240, 240, 240), 1)
                for event in events:
                    evidence.persist(event, rendered)
                    alert_times.append(event.source_time)
                writer.write(rendered)
        finally:
            writer.close()
        policy_pass = len(expected) == len(alert_times) and all(
            abs(a - b) < 1e-9 for a, b in zip(expected, alert_times))
        metrics = score_events(list(scenario.true_entries), alert_times)
        relaxed = score_events(list(scenario.true_entries), alert_times, window=3.0)
        late = relaxed["true_positives"] - metrics["true_positives"]
        late_matches += late
        for key in totals:
            totals[key] += metrics[key]
        all_delays.extend(metrics["alert_delays_seconds"])
        result = {"scenario": scenario.name, "description": scenario.description,
                  "session_id": session_id, "ground_truth_entries": list(scenario.true_entries),
                  "expected_policy_alerts": expected, "observed_alerts": alert_times,
                  "policy_pass": policy_pass, "metrics": metrics, "late_matches_within_3s": late,
                  "video": f"sessions/{session_id}/annotated.mp4", "frames": frames, "fps": fps}
        results.append(result)
        repository.finish_session(session_id, "completed", result)
        (session_dir / "run.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

    tp, fp, fn = (totals[key] for key in ("true_positives", "false_positives", "false_negatives"))
    summary = {**totals, "precision": tp / (tp + fp) if tp + fp else None,
               "recall": tp / (tp + fn) if tp + fn else None,
               "mean_alert_delay_seconds": sum(all_delays) / len(all_delays) if all_delays else None,
               "policy_checks_passed": sum(row["policy_pass"] for row in results),
               "scenario_count": len(results), "assessment_seconds": assessment_seconds,
               "rule_engine_only_fps": frames * len(results) / max(assessment_seconds, 1e-9)}
    summary["late_matches_within_3s"] = late_matches
    report = {"schema_version": 1, "created_at": utc_now(), "output_dir": str(root),
              "matching_window_seconds": .5, "recovery_seconds": recovery_seconds,
              "summary": summary, "scenarios": results,
              "limitations": ["Artificial tracked observations; detector and tracker are bypassed.",
                              "Metrics describe only these hand-authored scenarios, not real surveillance accuracy.",
                              "The original large-jump ID switch and ambiguous handoffs are intentionally left unresolved.",
                              "A late recovered crossing still fails the unchanged 0.5s scoring window; late matches are reported separately.",
                              "Initial inside presence is not labelled as a witnessed entry; boundary jitter stays in the configured uncertainty margin."]}
    (root / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report
