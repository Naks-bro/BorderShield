# Phase 6 — Data and annotation strategy

8 December 2026. Status: feasible collection/evaluation plan recorded;
representative footage and a frozen held-out dataset are still missing.

## Availability and selection

| Source | Verified availability / suitability | Use |
| --- | --- | --- |
| i-LIDS Sterile Zone | [Home Office guidance](https://www.gov.uk/guidance/imagery-library-for-intelligent-detection-systems) identifies the scenario, but the guidance is withdrawn; current access/licence is not established | Relevant lead, not a promised download |
| FOLDOUT study data | [Patino et al. data statement](https://www.mdpi.com/1424-8220/22/19/7351) explicitly says supporting data are not public | Research comparison, not the immediate test source |
| Existing `data/clips/vtest.avi` outside this repository | General-surveillance clip used for plumbing/speed checks; user found its quality unsuitable for realistic border testing | Smoke/performance checks only; no border-accuracy claims |
| Synthetic tracked observations | Fourteen deterministic scenarios built into `simulation.py`; known coordinates/events | Event-engine regression and ablation; bypasses detector/tracker |
| Own staged indoor recordings | Not yet available in this environment | Preferred next source for relevant repeatable evaluation and physical demo |

No large dataset was downloaded, no third-party footage added to Git, and no
permission to redistribute a dataset is assumed from its public visibility.

## Recording protocol

Use one fixed camera and marked zone. Record separate development and test
sessions under normal and low indoor light. Include ordinary walking outside,
initial occupancy, entry, exit/re-entry, partial occlusion, multiple nearby people,
and no-entry intervals. Preserve full recordings rather than only successful
crossings. Record resolution, FPS, distance, view angle, lighting and duration.
Use consenting participants and an appropriate controlled recording area.

Label each source with: clip ID, file checksum, provenance/permission, recording
session, scene conditions, polygon, event type, person/trajectory label and true
crossing time. For detector evaluation add person boxes with frame indices.
Ground-truth actor labels are annotation aids, not identities inferred by the app.
Keep annotation uncertainty explicit, especially where a crossing is hidden.

## Split and leakage control

Assign complete recording sessions to development, validation and held-out test
before threshold tuning. Do not randomly split adjacent frames or augmented
copies. Reserve at least one independent session for final testing; exact counts
depend on the footage actually collected. No training split is needed until
fine-tuning is explicitly justified and approved.

Compare identical clips/settings with recovery off/on. Match one alert to one
ground-truth entry within a predeclared window; duplicates and late matches remain
visible. Keep non-entry duration for false-alert rates. Review both misses and
false alarms before proposing changes; never tune on the held-out test session.

## Gate

Proceed with deterministic engineering checks and limited unlabelled speed tests.
Real event-quality evaluation remains pending data collection and annotation.
There is no defensible real-world precision/recall figure yet.
