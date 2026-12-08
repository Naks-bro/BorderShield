# Phase 2 — Survey paper audit

Reviewed 8 December 2026. Status: material claims audited; unresolved references
are explicitly unverified. This is not a corrected or publication-ready paper.

## Input and method

Read all 14 pages of the Basecamp `G15-SurveyPaper.pdf` (SHA-256 recorded in
Phase 1), extracted its full text and visually inspected pages 7, 8 and 10 for
the benchmark table and figures. Compared key claims with the original ByteTrack,
YOLOv10, YOLOX and Sultani publications and the official Ultralytics catalogue.
Original survey and Basecamp content were not modified.

## Findings

| Survey claim / location | Classification | Evidence and required correction |
| --- | --- | --- |
| YOLOv21 is the latest Ultralytics architecture; pages 1–11 | Incorrect attribution / unsupported model identity | Reference [5] is a real review of YOLO27, YOLO26, YOLO11, YOLOv8 and YOLOv5, not a YOLOv21 architecture paper. The official released-model catalogue does not identify this proposed YOLOv21. Do not substitute another version number without checking every architectural claim |
| YOLOv21 has 14.8M parameters, 58.1 mAP and under 3.8 ms latency; pages 4–7 | Unverified | No identified experiment, checkpoint, dataset split or traceable benchmark row supports this combination. Remove from any results claim |
| Spatial-channel downsampling, PSA and consistent dual assignments belong to YOLOv21 | Incorrect attribution | These concepts are described in the YOLOv10 paper. Similar terminology does not establish an additional architecture |
| NMS-free inference means zero latency / no post-processing; pages 2–5, 11 | Incorrect | Removing NMS does not remove decoding, model computation, association, encoding or I/O latency. Report measured latency for a specified pipeline |
| YOLOv10-B: 50.3 AP and 4.6 ms; page 7 | Incorrect variant/measurement pairing | Original paper Table 1 reports B at 52.5 AP and 5.74 ms end-to-end, versus 5.67 ms forward-only, on its stated setup. Other rows/configurations must not be combined |
| YOLOX-L: 51.2 AP and 10.5 ms; page 7 | Unverified pairing | The cited original report abstract gives L at 50.0 AP and 68.9 FPS on V100. A later benchmark may differ, but requires its exact version, runtime and table |
| Sultani original MIL method: 84.8 AUC; page 7 | Incorrect attribution | The supplied original CVPR paper Table 2 reports 75.41 AUC for the constrained proposed method. No source for 84.8 is established here |
| ByteTrack: 63.1 MOTA, 30+ FPS; page 7 | Incorrect metric; incomplete hardware context | Original abstract reports MOT17 test 80.3 MOTA, 77.3 IDF1 and 63.1 HOTA at 30 FPS on one V100. These are paper results, not BorderShield measurements |
| ByteTrack associates low-confidence boxes | Verified principle | The original method uses secondary association of lower-score detections. Detector filtering can discard useful boxes before the tracker sees them |
| ByteTrack prevents loss through temporary occlusion; page 10 | Partially supported / overstated | It is intended to improve association, not guarantee continuity. Missed tracks and ID switches still need explicit tests |
| MIL learns from video-level labels | Verified principle | Sultani et al. use weak supervision; this does not validate arbitrary fence-scaling or loitering rules in BorderShield |
| RGB/thermal guarantees 24/7 visibility regardless of weather; pages 5, 9 | Unsupported universal guarantee | No all-weather test protocol supports this statement. Sensor fusion is outside the approved initial application |
| COCO person/vehicle class determines an unauthorized threat; page 8 | Incorrect inference | Object category does not establish authorization, identity or intent. An alert must refer to a predefined observable zone rule |
| COCO pretraining guarantees distant/occluded border sensitivity; page 8 | Unverified | Domain-specific performance requires labelled representative footage |
| Weighted dwell/ZoneRisk threat score; page 9 | Proposed, unvalidated | No calibrated weights, operational labels or comparative evaluation are supplied. Do not implement it as an established threat measure |
| Single still image establishes persistent tracking / real-time execution; Figure 2 | Unsupported evidence | A screenshot establishes neither temporal continuity nor throughput. The shown stock-image watermark also requires provenance review before reuse |

## Reference integrity

References [1]–[4], [6], [7], [12], [14] and [16] identify recognizable detector,
tracking or learning publications. Existence and general relevance do not verify
every attached claim. [2] and [18] duplicate the same YOLOv4 paper. [10] cites
Dean et al. on large-class detection beside a Faster R-CNN statement; it is not
the original Faster R-CNN reference. [8] concerns cross-depiction, [11] agriculture,
and [19] autonomous vehicles; none alone establishes border operational results.

The precise bibliographic records for [9], [11], [13]–[17], [19] and [22] still need
publisher-level checking before formal submission. Exact-title searches did not
establish [20], [23], [24] or [25]. [21] also remains unverified. Search failure
does not prove fabrication; retain these only after locating the actual publisher
record and full text. Do not invent replacement DOIs or authors.

Reference [5] is arXiv:2510.09653, originally submitted in 2025 and revised in
2026. Its version/date must be cited explicitly; neither its evolving title nor a
preview architecture proves that released weights exist for every discussed model.

## Traceable sources

- [Official supported-model catalogue](https://docs.ultralytics.com/models/).
- [Sapkota and Karkee review, version 4](https://arxiv.org/abs/2510.09653v4).
- [YOLOv10, original authors](https://arxiv.org/abs/2405.14458), Table 1 in the locally available paper.
- [YOLOX, original authors](https://arxiv.org/abs/2107.08430).
- [ByteTrack, original authors](https://arxiv.org/abs/2110.06864).
- [Sultani et al., original CVPR paper](https://openaccess.thecvf.com/content_cvpr_2018/papers/Sultani_Real-World_Anomaly_Detection_CVPR_2018_paper.pdf), Table 2 in the locally available paper.

## Decision for development

Keep the existing selectable pretrained YOLO26n/YOLO11n adapter and factual entry
events. Do not add YOLOv21, sensor fusion, a weighted threat score or an accuracy
claim from this survey. The implementation scope was previously approved; this
audit corrects its research inputs rather than creating a new scope.

Gate: the survey cannot be used unchanged as verified technical evidence.
Unverified references require resolution before academic submission. Proceed to
source-based comparison while retaining these limitations.
