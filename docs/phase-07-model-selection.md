# Phase 7 — Model comparison and provisional selection

8 December 2026. Status: local compatibility/size verified and existing timing
results reconciled; final quality-based selection remains open.

Both explicit local checkpoints loaded through the application's offline adapter.
YOLO26n has 2,572,280 parameters and a 5,544,453-byte checkpoint; YOLO11n has
2,624,080 parameters and a 5,613,764-byte checkpoint. These are measured local
artifacts, not assumptions from a marketing table.

| Model | SHA-256 | Earlier CPU decode + detection/tracking FPS, two orders |
| --- | --- | --- |
| YOLO26n | `9b09cc8bf347f0fc8a5f7657480587f25db09b34bf33b0652110fb03a8ad4fef` | 12.54, 11.86 |
| YOLO11n | `0ebbc80d4a7680d14987a577cd21342b65ecfd94632bd9a8da63ae6417644ee1` | 9.26, 13.48 |

Raw earlier runs: ignored `data/benchmark-100-frames.json` and
`data/benchmark-100-frames-reversed.json`, dated 8 December 2026. Each uses the
same 100 frames, five warm-up frames, 640-pixel inference, confidence 0.35 and CPU.
Process RSS ranged approximately 448–462 MiB and includes shared allocations.
The comparison measures decode plus detection/tracking, not UI/evidence encoding.
Reversed order changes the apparent winner; no statistically supported speed
ranking, sustained real-time guarantee or detection-quality ranking follows.

The common clip SHA-256 is
`45cddc9490be69345cbdab64ca583be65987e864ca408038e648db99e10516cf`.
It has no accepted border-event ground truth. COCO benchmark values in
[YOLO26](https://docs.ultralytics.com/models/yolo26/) and
[YOLO11](https://docs.ultralytics.com/models/yolo11/) documentation are provider
results on other data/hardware, not these application's results.

## Alternatives and deployment tradeoffs

The [original YOLOX implementation](https://github.com/Megvii-BaseDetection/YOLOX)
offers lightweight variants and export paths. YOLOv8n is also represented in the
Phase 3 source comparisons. Neither has been installed or benchmarked in this
milestone: replacing the integrated adapter adds compatibility/evaluation work
without evidence of an actual gap. Keep them as fallback candidates rather than
claiming they lost an experiment that never ran.

The [provider's licence terms](https://www.ultralytics.com/license) require
separate review before distribution/deployment. No project licence is selected
or weights redistributed by this phase. Runtime is local CPU PyTorch; GPU/export
compatibility, quantization effects and other operating systems remain untested.

Keep YOLO26n provisionally selectable alongside YOLO11n, as already approved.
Final selection requires labelled detection/event quality and repeated comparable
full-pipeline timing; speed alone is insufficient.
