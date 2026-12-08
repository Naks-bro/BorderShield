# Phase 3 — Existing solutions

Source inspection: 8 December 2026. Status: bounded source comparison completed;
competitor runtime/accuracy reproduction and exhaustive literature review remain open.

## Reproducible source scope

Fetched shallow Git metadata and selected source blobs into `/tmp`, excluding
datasets, weights and generated outputs. No competitor code was installed or run.
Unauthenticated GitHub API calls were rate-limited; Git transport succeeded.
These are static observations, not reproduced performance results.

| Repository / inspected revision | Source evidence | Limitations observed |
| --- | --- | --- |
| [Falcon](https://github.com/rezwan-codes/AI-Based-Threat-Detection-for-Border/tree/53c32fc57b6c135a49947372eb77fa387f5fbc60), `53c32fc` | `Border_threat_detection.py`: YOLO person/fence detection, explicit ByteTrack, smoothed fence line, head-position up/down crossings, optional near-fence persistence, 45-second per-ID alert cooldown and Twilio notification | Hardcoded Windows weights/video paths, import-time model/client construction and default repeated video looping. These require adaptation for a reproducible offline single-pass comparison. No benchmark was rerun |
| [subhayudas](https://github.com/subhayudas/Border-Surveillance-System/tree/b1b47e3df79b27c465ad2fee7a7915c48f54322c), `b1b47e3` | `src/detection.py`: YOLOv8n, nearest-centre behavior association, dwell/area loitering, aspect-ratio crawling, fence change analysis and a directional BorderCrossingDetector with cooldown | Source checks include threshold-based associations and nominal fixed crossing confidence. Lost observations can break continuity; dependencies have broad minimum versions. No established operational accuracy from these heuristics |
| [keshav-077](https://github.com/keshav-077/AI-Driven-Border-Security-and-Strategic-Management-System/tree/aca23d50249704216e40214e64f4f358b04aceed), `aca23d5` | Code cells of `trainingpersons.ipynb`, `Faces.ipynb`, and `trainingweapons&Mini Project.ipynb`: YOLO person/weapon training/inference, Haar face detection, LBPH recognition and OSNet components | Notebook magics, pip installs and machine-specific paths; no source-verified polygon entry workflow established in the inspected cells. Identity components are outside BorderShield scope |
| [KAVACH](https://github.com/ritvik302005/KAVACH/tree/6833bdf8ee15de6898c37c86bfcb9476f38f8ace), `6833bdf` | `backend/app/detect.py`, `tracking.py`, `geometry.py`, `config.py`: tracked detections, box-overlap zones, tripwire contact or centre-path intersection, loiter timer, zigzag/surge rules, scoring and consecutive-evaluation debounce. `backend/tests/test_detection.py` contains associated tests | Substantial overlap. A zone-contact or tripwire alert has different semantics from bottom-centre outside-to-inside entry. Its tests were read selectively, not executed; no comparative accuracy established |
| [BorderGuard AI](https://github.com/avartan007/BorderGuard-AI/tree/cdc57eb2762b7ae60bda9877bf1d874ecd2c2cd8), `cdc57eb` | `threat_core.py`: image prediction, sampled-frame video prediction, class/count-based score, report generation and optional language-model helper. `requirements.txt` and `scripts/smoke_test.py` inspected | README names backend modules absent from the inspected Git tree. The current video function uses predict on sampled frames, not a demonstrated track-based crossing evaluator. README ensemble/tracking claims cannot be treated as verified runnable behavior |

Falcon, KAVACH and subhayudas already represent boundary/movement concepts.
Do not claim novelty for integrating those concepts. A different reference point,
storage engine or dashboard framework is an engineering choice, not by itself a
new scientific contribution.

## Dependencies, licensing and reproducibility

Falcon's inspected script imports OpenCV, NumPy, Ultralytics and Twilio; no root
requirements file was established from the inventory. subhayudas lists Python CV,
scientific packages, FastAPI and notification packages with lower-bound pins.
KAVACH pins FastAPI, Torch, OpenCV and Ultralytics and includes optional stream,
serial and OCR dependencies. BorderGuard pins its Torch pair but permits ranges
for several other dependencies, including its Streamlit interface.

MIT licence files were inspected for keshav-077 and BorderGuard. A root licence
file was not established for the other three in the inspected tree inventories.
No source was copied into BorderShield; dependency and model terms remain separate
from each repository's own licence. No third-party licensing conclusion here is
legal advice or authorization to redistribute models/assets.

## Academic and commercial comparison

| Primary source | Established relevance | What it does not establish |
| --- | --- | --- |
| [Lohani et al., Sensors 2022](https://doi.org/10.3390/s22093601) | Defines perimeter intrusion separately from general anomaly detection and discusses event-oriented evaluation | Does not validate our implementation or prove a novel contribution |
| [Patino et al., Sensors 2022](https://doi.org/10.3390/s22197351) | Investigates forbidden-area detection using PIR, thermal/visual sensing, weighted maps and tracking on FOLDOUT data | Not a comparable RGB-only laptop experiment; its data availability statement says supporting data are not public |
| [DHS BSS privacy assessment](https://www.dhs.gov/sites/default/files/publications/privacy-pia-cbp022-bss-september2018.pdf) | Official programme documentation was located in search | Direct page/PDF opening failed in this pass; no full-document technical or accuracy claims are established |
| [BEL export booklet](https://bel-india.in/wp-content/uploads/2023/05/BEL-Export-Booklet.pdf) | Official search excerpt describes BOSS using radar and electro-optical sensors | Direct PDF opening failed; search metadata is insufficient for comparative cost or performance claims |
| [Pelco perimeter products](https://www.pelco.com/cameras/perimeter) and official catalogue | Vendor offers perimeter cameras/analytics; current catalogue advertises intrusion and object-loitering capabilities | Vendor descriptions are not independent benchmarks; no common labelled trial against BorderShield was run |

## Remaining work

Any numerical competitor comparison requires compatible event definitions,
licensed common clips, fixed revisions/environments and executed tests. Broader
context/anomaly literature remains a shortlist, not an exhaustive novelty search.
The following phase therefore identifies testable contribution candidates only.
