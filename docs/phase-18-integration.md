# Phase 18 — Integration and failure consistency

8 December 2026. Status: approved application integrated, finalization bug fixed
and deterministic suite passing; physical camera acceptance remains pending.

Setup, monitor and history share one session controller. Source/zone/model settings
are captured at start; refresh preserves the worker. The bounded latest preview,
factual alerts, JPEG evidence, SQLite history, JSON exports and system-health
values are integrated. File/camera pause semantics differ intentionally. Closing
the UI eventually stops an unattended worker through its lease.

## Change in this phase

`controller.py` previously completed the SQLite session before writing `run.json`.
If metadata writing failed, live status became failed while history still said
completed. Finalization now attempts metadata first and records a metadata failure
in the authoritative session result. If the database final update fails, live
status is failed and metadata is updated to report that failure when writable.
Multiple finalization errors are retained instead of replacing the first error.

An unavailable database cannot be forced to accept a failed state; in that case
its prior starting state may remain. This is explicitly tested and reported,
rather than falsely claiming consistency across unavailable storage. Filesystem
and SQLite operations still do not form one crash-atomic transaction.

`tests/test_pipeline.py` adds three failure cases: metadata unavailable, database
final update unavailable, and both unavailable. They verify failed live status,
stored result where writable, decodable previously committed evidence, error
preservation and worker/resource cleanup. Existing successful output behavior is
covered by the full pipeline test.

## Fresh validation

- Targeted pipeline suite: 12 passed in 5.33 seconds.
- Full deterministic suite after the fix: 103 passed in 36.09 seconds, including
  UI worker preservation, geometry, continuity, storage and security regressions.
- Bandit scan of application source: zero findings, zero scan errors.
- `git diff --check`: clean.

The fresh real-model smoke completed 30 frames and three events; all 30 MP4
frames and all three JPEGs were decoded. That process started before the
finalization fix, so it verifies the vision/output path, not a new real-model
execution of the changed finalizer. The changed finalizer is exercised by the
full successful pipeline test and the three injected-failure regressions.

No physical camera exists in this execution environment. No usability study,
representative accuracy trial or remote deployment claim is made.
