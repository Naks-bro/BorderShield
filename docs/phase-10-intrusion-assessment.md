# Phase 10 — Intrusion semantics

8 December 2026. Status: existing assessment design and deterministic coverage
reviewed; heuristic effectiveness on representative footage remains unverified.

## Ordinary entry

Use the bounding box's bottom-centre as a ground-position approximation. Polygon
vertices are normalized; validation rejects degenerate/self-intersecting/outside
coordinates and excessive input. Point-in-polygon and distance to every edge
produce inside/outside/boundary classification, including concave shapes.

An entry requires the same session track to have known outside membership followed
by definite inside membership. First appearance inside establishes occupancy only.
A confirmed outside observation rearms for another entry. There is no ordinary
temporal confirmation delay or global cooldown; one state transition produces one
event. Untracked detections never establish a crossing.

The default boundary margin is 0.005 of the shorter image side. Boundary readings
do not change membership. Ordinary membership expires after one second without a
definite observation; stale tracks cannot silently retain an outside state.
Source time must be finite and nondecreasing. Reset clears all track membership.

## Optional inferred continuity

Default recovery retains context for at most three seconds and uses bounded
displacement, box-size compatibility and a short velocity prediction. A new ID
requires prior movement in a compatible direction, mutually unique association,
no claim on a still-visible predecessor, and at least two observations. A tentative
handoff must not let a one-frame ghost consume the predecessor. Ambiguity is
rejected rather than resolved by an arbitrary nearest-person guess.

Recovery events are `possible_zone_entry` with `inferred: true`, method, previous
ID, gap, distance and confirmation count. They are not verified identities.
Set `recovery_seconds=0` for the ordinary baseline. Window, speed and distance are
settings; additional confidence/size/confirmation constants currently live in the
assessment implementation and should not be described as calibrated thresholds.

## Verification and exclusions

`test_geometry_assessment.py` and `test_continuity.py` exercise scaling, concavity,
entry, jitter, initial inside, missing observations, expiry, duplicate IDs,
same/new-ID recovery, ambiguous/visible neighbours, size/confidence mismatch,
ghost handoffs, session reset and varied smooth trajectories. The complete suite
passed 100 tests before this documentation pass.

Loitering, repeated approach, intentional evasion and weighted threat scores are
not implemented or inferred. Exit/re-entry detection is not a separate behavior
classifier. Research effectiveness must be measured against the frozen baseline
and scoring window, including missed and late alerts.
