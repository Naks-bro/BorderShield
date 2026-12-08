# Phase 15 — Tracking integration

8 December 2026. Status: ByteTrack adapter implemented and deterministic
continuity/lifecycle tests passing; representative tracking accuracy unmeasured.

The vision adapter calls the selected local model with `persist=True` and
`tracker="bytetrack.yaml"`. Only currently returned tracked person boxes become
Track records. Untracked detections and absent current observations are not
invented into visible tracks. Each session owns a new model/tracker; camera
resume explicitly resets tracker and assessment after capture is reopened.

Temporary IDs are session-local associations. ByteTrack may lose observations or
change IDs; it does not recognize a person's identity. The application's optional
geometric continuity is a separate assessment heuristic, not a modification of
ByteTrack or proof of identity. See Phase 10 for its safeguards and inferred labels.

Fresh complete-suite execution passed 100 tests. Tests include brief/long absence,
ID reuse/change, multiple tracks, visible/ambiguous neighbours, ghost handoffs,
size/confidence rejection and session/camera reset. The real-model smoke follows
the full adapter but does not measure IDF1/HOTA without labelled trajectories.

Detector confidence 0.35 is an engineering default. It can discard low-score
detections before ByteTrack association; the survey's claim about using lower
confidence boxes does not mean our filtering retains every possible detection.
Any confidence/ByteTrack tuning requires controlled ablation against labelled
quality, including its effect on false alerts and latency.

No competitor tracker runtime, IDF1/MOTA/HOTA experiment or physical occlusion
demonstration was performed in this phase. Preserve these as open evaluations.
