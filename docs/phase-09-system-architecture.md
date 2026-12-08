# Phase 9 — Current modular-monolith architecture

8 December 2026. Status: implemented architecture reconciled with approved scope.

```mermaid
flowchart LR
  UI[Streamlit or CLI] --> C[SessionController]
  C --> V[VideoInput]
  V --> F[Frame]
  F --> Y[YoloTracker: person detection and ByteTrack]
  Y --> T[Track observations]
  T --> A[IntrusionEngine and Zone]
  A --> E[Event]
  E --> R[Annotated image and evidence manager]
  R --> D[(SQLite and JPEG files)]
  C --> P[Latest preview and status]
  P --> UI
  D --> H[History and JSON export]
```

## Interfaces and ownership

- `Frame`: frame index, source time, capture UTC and image.
- `Track`: session-local temporary ID, confidence and bounding box.
- `Zone`: identifier and normalized vertices; geometry is independent of vision/UI.
- `Event`: UUID, session ID, source/UTC times, track/zone, confidence, reference
  position, triggering frame, explanation, snapshot and optional continuity metadata.
- `Settings`: source, weights, data directory, detector/timing/geometry/recovery
  parameters, output and bounded-run options.
- `Status`: lifecycle state, counts, elapsed/processing FPS, CPU/RSS, error/latest event.

Each SessionController owns one worker, fresh tracker, input and assessment state.
Streamlit stores that controller across refreshes; workers do not call Streamlit.
Only the latest rendered frame is held for preview. Recorded frames are processed
consecutively; UI refresh does not consume or enqueue input frames.

The vision adapter can integrate detection and ByteTrack while assessment/storage
remain independently testable. Fake factories replace source/tracker in integration
tests. Models/cameras are initialized during processing, not module import.

## Lifecycle, configuration and failures

`idle → starting → running`; pause requests pass through `pausing → paused`;
resume returns to running. Stop/EOF/failure terminate the worker and release
resources. New sessions require a new controller/UUID. File pause retains capture
without consuming frames; camera pause closes capture and resume resets tracking
and membership after reopening. An unattended UI lease stops processing.

Settings are captured with each session. Local pretrained weights are explicit;
monitor start performs no weight download. SQLite is authoritative, snapshots
are relative to its data root, and JSON is an export/metadata format rather than
a second mutable event database. A failed evidence write/insert fails the run;
already committed events remain available.

Known review item: the current finalizer writes the database terminal result
before `run.json`. A subsequent metadata write failure can leave live status
failed but stored status completed. Address this narrow consistency bug during
integration, with an injected metadata-write failure test. No architecture
replacement or additional service is needed.
