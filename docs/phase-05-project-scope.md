# Phase 5 — Scope reconciliation

8 December 2026. Status: previously approved software scope recorded; final
research contribution and physical-demo acceptance remain pending.

## Existing approval

The user explicitly requested implementation of the detailed development plan in
this conversation: one source, person detection, ByteTrack, one polygon,
outside-to-inside events, snapshots, local SQLite/JSON history and Streamlit.
The user also requested simulations and benchmarking, then a tested commit.
This is the governing software baseline; it is not a new scope freeze inferred
from a research document. Today the user requested faster phase progress and
one commit per phase. No additional behavior rule is approved by this record.

## Problem and objectives

Provide a local operator with an evidence-backed alert when a tracked person
moves from known outside to inside a configured zone. Preserve enough information
to review that event after restart. Operate from a recorded clip or local camera
on the available CPU environment, using explicit local pretrained weights.

The baseline must distinguish initial occupancy, uncertain boundary observations,
ordinary movement and an observed entry. Any recovered continuity event is marked
possible/inferred, not presented as a verified identity or witnessed trajectory.

## Acceptance and demonstration

| Requirement | Acceptance evidence / current state |
| --- | --- |
| Offline video-to-evidence workflow | Deterministic integration checks and real-model smoke output; repeat final checks after source changes |
| Correct entry semantics | Unit trajectories: genuine entry, initial inside, jitter, exit/re-entry, expiry and multiple people |
| Durable history | SQLite events and decodable snapshots; restart queries and JSON export tested |
| Resource/lifecycle behavior | File EOF, pause/resume/stop, injected failures and fake-camera release/reopen checks |
| Operator workflow | Streamlit setup, polygon confirmation, monitor and history; UI refresh must preserve the worker |
| Real camera demonstration | Pending camera availability and staged crossing in a physically marked indoor area |
| Accuracy/false-alert claims | Pending representative labelled held-out footage |
| Research contribution | Phase 4 proposes a question; no novelty or superiority is frozen |

The 5–15 processed-FPS range remains an exploratory target. No fixed real-time
guarantee or minimum accuracy is newly approved here. A future final evaluation
must agree its quality/delay thresholds before inspecting test-set results.

Excluded: thermal/RF/radar, multiple cameras, cross-camera identity, drones as a
required class, cloud inference, custom training, complex threat scores and
deployment hardware purchases. Loitering, repeated-approach analysis and audible
alarms remain future features requiring explicit approval.

## Research gate

Final problem wording, contribution and quality thresholds must be presented for
approval once Phase 4's evidence gaps are addressed. Later phase records describe
the approved application and necessary validation; they do not imply that this
research gate or the physical demonstration has passed.
