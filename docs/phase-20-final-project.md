# Phase 20 — Current handoff and demonstration readiness

8 December 2026. Status: technical handoff prepared; final research/project and
physical demonstration are **not complete**. A checkpoint for every roadmap phase
does not mean every acceptance gate passed.

## Current system

BorderShield is a local Python modular monolith. Video/camera input feeds
pretrained person detection and ByteTrack, then one normalized polygon and
outside-to-inside assessment. Events carry supporting observations and annotated
JPEGs in local SQLite/JSON history. Streamlit and CLI share one worker/controller.
Optional continuity is marked inferred. No identity or malicious intent is inferred.

The source baseline was already implemented in `0b2f57e`. This phase pass audited
research inputs, reconciled its architecture and validated execution. Its source
change is the Phase 18 finalization fix: metadata failure no longer leaves a
successfully writable history row incorrectly completed. Three new failure
regressions retain committed evidence and check errors/resource cleanup.

## Checkpoints

| Phase | Record | Commit |
| --- | --- | --- |
| 1 | [Reconnaissance](phase-01-project-reconnaissance.md) | `c263761` |
| 2 | [Survey audit](phase-02-paper-audit.md) | `cb63a20` |
| 3 | [Existing solutions](phase-03-existing-solutions.md) | `8fe137d` |
| 4 | [Research question and evidence limits](phase-04-research-gap.md) | `f083b2c` |
| 5 | [Scope reconciliation](phase-05-project-scope.md) | `e593f31` |
| 6 | [Dataset strategy](phase-06-dataset-strategy.md) | `b4de77f` |
| 7 | [Model comparison](phase-07-model-selection.md) | `279d3ce` |
| 8 | [Training decision](phase-08-transfer-learning.md) | `c9f79b6` |
| 9 | [Architecture](phase-09-system-architecture.md) | `4860fcc` |
| 10 | [Intrusion semantics](phase-10-intrusion-assessment.md) | `4df4883` |
| 11 | [Alerts and evidence](phase-11-alert-design.md) | `30532e0` |
| 12 | [Storage and dashboard](phase-12-storage-dashboard.md) | `69fca7c` |
| 13 | [Environment](phase-13-environment.md) | `7fa4158` |
| 14 | [Detection baseline](phase-14-detection-baseline.md) | `7a58e9a` |
| 15 | [Tracking](phase-15-tracking.md) | `20b0a6a` |
| 16 | [Restricted zone](phase-16-zone-intrusion.md) | `939d315` |
| 17 | [Approved context assessment](phase-17-context-assessment.md) | `87c6c3e` |
| 18 | [Integration and source fix](phase-18-integration.md) | `02c048e` |
| 19 | [Evaluation and performance limits](phase-19-evaluation.md) | `b9451af` |
| 20 | This handoff, README and agent continuation pointer | Commit containing this file |

Each phase has a Git checkpoint. This agent did not invoke `git push`; remote
publication status was not freshly verified. Inspect a checkpoint with
`git show <commit>`. To undo a specific phase while preserving history, review and
use `git revert <commit>`; later dependent changes may require conflict resolution.
No reset or automatic rollback was performed. Git reverts do not restore ignored
runtime data or external Basecamp edits; back those up separately when needed.

## Evidence that can be stated

- Post-fix deterministic suite: **103 passed**, including UI worker preservation
  and three finalization-failure cases. Bandit: zero findings/scan errors.
- Environment compatibility: all 66 installed packages compatible, CPU-only.
- Real-model smoke: 30 decoded output frames and three decodable snapshots.
- A later six-frame real profile also decoded fully and stored matching successful
  SQLite/metadata results after the source fix.
- Two synthetic fourteen-case comparisons: 1,120 fully decoded frames, identical
  truth and timing gate. Recovery adds a timely detection and a late recovery;
  it does not solve every missed event or prove real-scene accuracy.

The slow full-pipeline run measured approximately **0.28 processing FPS**, below
the exploratory target. Earlier short speed-only results are not a real-time
application guarantee. See Phase 19 before quoting any throughput or quality.

## Demonstration workflow

1. From the repository, run
   `.venv/bin/python -m streamlit run src/bordershield/app.py` and open its HTTP URL.
2. Select an existing local source/weights, load the first frame and confirm a
   polygon appropriate to that source. Do not open the child HTML file directly.
3. Start monitoring, review status and preview, then stop and inspect History.
   Check the supporting event/JPEG and export its JSON.
4. For a physical demonstration, connect a camera, mark the indoor zone and stage
   benign movement, an entry, exit/re-entry and a brief occlusion. Record what
   actually happens, including errors/misses. This step has not been performed.

An honest presentation can explain the pipeline, distinguish observed/inferred
events, show saved evidence and describe deterministic tests. It must also state
the missing representative footage, performance issue and unverified physical
demo. The survey's unsupported YOLOv21/benchmark claims must not be carried over.
No formal slides, final academic report, patent claim or publication was produced.

## Open gates before final submission claims

1. Collect/licence and label representative footage with independent recording
   sessions; freeze quality/delay criteria before looking at test results.
2. Resolve unverified survey references and complete broader prior-art coverage
   before approving a contribution. Algorithmic novelty is not established.
3. Repeat controlled sustained profiling and resolve the observed throughput gap;
   select a detector using quality and performance, not version number or speed alone.
4. Physically verify camera controls, normal/low-light crossings and the marked-zone
   demonstration. No camera device was exposed during this pass.
5. Prepare/review the final college deliverables against actual evidence. Do not
   label the project, research gates or deployment readiness complete prematurely.

## Shared record

As requested in the roadmap's Phase 20, a dated engineering addendum was appended
to the existing [Basecamp master](https://app.basecamp.com/6301428/buckets/49647496/documents/10581162637).
Its title and original historical text were verified preserved after writing;
no duplicate master or message was created. The addendum records verified
development/tests and explicitly retains unresolved gates. No other Basecamp
record was changed. The Basecamp skill's instruction check returned no additional
project instructions.

Continue from these open gates and the current source. Do not restart or silently
replace the working application because an older source describes a clean start.
