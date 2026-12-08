# Phase 4 — Research gap and evaluation question

8 December 2026. Status: evidence-bounded research direction proposed;
algorithmic novelty is not established.

## What is already solved or represented

The source revisions in Phase 3 implement person detection, tracking, polygon or
line geometry, loitering, selected movement rules, dashboards and filtering.
ByteTrack already aims to reduce fragmented tracks. The perimeter survey already
addresses event definitions and evaluation. These are prior art, not our novelty.

The bounded review does not establish that all competitors lack robust recovery,
traceable evidence or affordable execution. Missing published evaluation in an
inspected file is an evidence gap, not proof that the capability does not exist.

## Proposed practical question

On a fixed single-camera RGB scene, does bounded continuity recovery improve
outside-to-inside event recall compared with the same pipeline with recovery
disabled, without an unacceptable increase in false alerts or delay?

This question matches the existing application and its known failure cases. It
does not require sensors, identity recognition, learned anomaly scoring or training.
It remains a hypothesis until representative held-out recordings are evaluated.

| Candidate contribution | Evidence now | Evidence still required |
| --- | --- | --- |
| Explicit event semantics | Known-outside entry differs from initial occupancy and box contact | Compare definitions and operational relevance; no novelty claim from semantics alone |
| Bounded continuity under missed detections/ID changes | Existing deterministic scenarios expose both recovered and missed events | Labelled real trajectories, crowded/occluded negatives and baseline ablation |
| Traceable evidence | Event includes position, explanation, session-local ID and inferred continuity details | Verify links and operator comprehension; no user study yet |
| Affordable execution | Short CPU timing experiments exist | Repeated sustained full-pipeline measurements with representative clips |

## Experiment design

Freeze the same detector weights, resolution, confidence, tracker configuration,
zone, timing and source recordings. Compare recovery disabled versus enabled.
Keep the scoring window fixed, currently 0.5 seconds for synthetic checks.
Report late detections separately, not as timely successes. Preserve unmatched
alerts, missed ground-truth entries and duplicate alarms in the result.

Include benign walking, initial occupancy, boundary jitter, true entries,
exit/re-entry, short/long occlusion, smooth ID change, visible neighbours,
ambiguous handoffs and different lighting. Split by recording session rather
than neighbouring frames. Tune on development footage only, then evaluate a
separate test recording with frozen thresholds.

Primary outcomes: event TP/FP/FN, precision/recall/F1, false alerts per unit time,
and delay distribution. Performance outcomes: measured processing and wall-clock
throughput, CPU time, process RSS and dropped/processed frame counts. Detection
AP requires box labels and a separate detector evaluation; it cannot be inferred
from event tests. Report undefined metrics as unavailable.

## Gate

The defensible current contribution is an implemented and tested engineering
baseline plus an evaluation protocol. Any claim of improved robustness, superiority
or a novel method remains pending. Further literature coverage and real data are
required before freezing a research contribution. Continue with the already
approved software scope; do not convert this proposal into an accepted novelty.
