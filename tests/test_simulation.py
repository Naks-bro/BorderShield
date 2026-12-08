import json

import cv2
import pytest

from bordershield.simulation import run_simulation, score_events
from bordershield.storage import EventRepository


def test_event_matching_counts_duplicates_late_and_missed():
    score = score_events([1, 3, 5], [1.2, 1.3, 4])
    assert score["true_positives"] == 1
    assert score["false_positives"] == 2
    assert score["false_negatives"] == 2
    assert score["alert_delays_seconds"] == pytest.approx([.2])
    assert score_events([], [1])["recall"] is None
    assert score_events([1], [0.9])["true_positives"] == 0


def test_simulation_preserves_known_failures_and_decodable_evidence(tmp_path):
    root = tmp_path / "simulation"
    report = run_simulation(str(root), recovery_seconds=0)
    summary = report["summary"]
    assert summary["scenario_count"] == summary["policy_checks_passed"] == 14
    assert summary["true_positives"] == 5
    assert summary["false_negatives"] == 4
    assert summary["false_positives"] == 0
    assert summary["recall"] == pytest.approx(5 / 9)
    assert json.loads((root / "report.json").read_text())["summary"] == summary
    repository = EventRepository(root)
    events = repository.events(limit=None)
    assert len(events) == 5
    for event in events:
        assert cv2.imread(str(repository.evidence_path(event["snapshot"]))) is not None
    for scenario in report["scenarios"]:
        capture = cv2.VideoCapture(str(root / scenario["video"]))
        decoded = 0
        try:
            assert capture.get(cv2.CAP_PROP_FPS) == 10
            while True:
                ok, image = capture.read()
                if not ok:
                    break
                assert image.shape == (480, 640, 3)
                decoded += 1
        finally:
            capture.release()
        assert decoded == 40
    with pytest.raises(FileExistsError):
        run_simulation(str(root))


def test_enhanced_simulation_keeps_original_truth_and_timing_gate(tmp_path):
    root = tmp_path / "enhanced"
    report = run_simulation(str(root))
    summary = report["summary"]
    assert summary["policy_checks_passed"] == summary["scenario_count"] == 14
    assert summary["true_positives"] == 6
    assert summary["late_matches_within_3s"] == 1
    assert summary["false_negatives"] == 3
    assert summary["false_positives"] == 1  # Late alarms fail the original 0.5s gate.
    cases = {row["scenario"]: row for row in report["scenarios"]}
    assert cases["long_gap"]["ground_truth_entries"] == [1.5]
    assert cases["long_gap"]["observed_alerts"] == [2.6]
    assert cases["continuous_id_switch"]["observed_alerts"] == [2.1]
    assert cases["id_switch"]["observed_alerts"] == []  # Do not accept a teleport to perfect the score.
    for name in ["outside_only", "initial_inside", "boundary_jitter", "visible_neighbor",
                 "size_mismatch", "stationary_predecessor", "ambiguous_handoff"]:
        assert cases[name]["observed_alerts"] == []
    events = EventRepository(root).events(limit=None)
    inferred = [event for event in events if event.get("continuity")]
    assert len(inferred) == 2
    assert all(event["event_type"] == "possible_zone_entry" for event in inferred)
