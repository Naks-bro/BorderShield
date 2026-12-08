# Phase 17 — Approved context rules

8 December 2026. Status: existing continuity ablation evaluated synthetically;
no additional behavior feature approved or implemented.

The current engine uses zone membership, track history, boundary uncertainty and
bounded continuity. Recovery is an engineering heuristic evaluated against the
same engine with recovery disabled. Its possible-entry events are explicit about
inference; it does not estimate intent, suspiciousness or authorization.

The fourteen-scenario rerun retains identical ground truth and a 0.5-second
matching window. Baseline: 5 timely TP, 0 FP, 4 FN. Recovery: 6 timely TP, 1 FP,
3 FN. One additional crossing is recovered late and remains outside the strict
timely gate. The strict FP is an unmatched late alert, not a fabricated benign
crossing. No alerts occur in the six no-entry scenarios. Policy checks pass
14/14 for both configurations but do not mean all ground-truth entries are found.

This is a narrow deterministic observation, not evidence of improved field
accuracy. Synthetic observations bypass YOLO and ByteTrack, and expected policy
outputs are hand-authored. Phase 19 records the artifacts and their decoding.

Loitering, repeated approach/crossing as a separate behavior category, evasive
movement, audible alerts and weighted threat scores are not added. They require
explicit rules, approval and comparative labelled evaluation. Adding them merely
to fill a roadmap phase would violate the approved initial scope.

The real-data research gate remains open: compare frozen baseline/recovery on
independent recordings, record both misses/false alerts and delay, and retain
cases where ambiguity is deliberately rejected. No novelty or superiority claim
is made from this phase.
