# Phase 19 — Evaluation and performance investigation

8 December 2026. Status: deterministic and bounded execution evidence recorded;
representative accuracy, sustained performance and physical-camera gates remain open.

## Fresh deterministic comparison

Replayed all fourteen scenarios with recovery disabled/enabled, keeping identical
ground truth, 640×480 output, 10 FPS source time, 40 frames per scenario and the
same 0.5-second one-to-one alert matching window. YOLO/ByteTrack are bypassed.

| Configuration | Timely TP | Unmatched FP | FN | Precision | Recall | Mean timely delay |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Recovery disabled | 5 | 0 | 4 | 1.000 | 0.556 | 0.060 s |
| Recovery enabled | 6 | 1 | 3 | 0.857 | 0.667 | 0.050 s |

One enabled-recovery alert is late: it counts as an unmatched FP plus an FN under
the unchanged gate, and separately as a late match within three seconds. Seven
of nine synthetic entries are eventually alerted, six timely. Large-jump ID
change and ambiguous handoff remain missed. Six no-entry scenarios produce no
alerts. Both configurations pass 14/14 policy checks, which is different from
ground-truth recall. These small hand-authored cases are not field accuracy.

Artifacts: ignored `data/phase19-baseline/report.json` and
`data/phase19-recovery/report.json`, including per-case truth/alerts and settings.
All 560 frames in each configuration's fourteen MP4s were fully decoded at
640×480. Policy compliance does not establish robustness of real detections.

## Actual video and performance limits

The fresh YOLO26n full-pipeline smoke in `data/phase14-smoke` processed 30 frames
and persisted three events. All 30 output frames decoded at 768×576/10 FPS;
all three JPEGs decoded and run metadata matched. Its session is
`a1668b51-4b74-45c9-89b7-b348a7ac9eab`.

It took 116.53 seconds elapsed and reported 0.282 processing FPS (approximately
0.257 frames/second including startup). This is materially below the exploratory
5–15 FPS target. Earlier short decode/tracking-only runs ranged 9.26–13.48 FPS;
they must not be presented as current full-application throughput. Different
measurement boundaries, startup and uncontrolled system conditions prevent a
fair direct attribution of the discrepancy.

A subsequent six-frame stage profile after the integration fix completed in
15.49 seconds, with 0.827 reported processing FPS. First inference took 5.99 s;
the next five took about 0.20–0.25 s each. Decode, annotate and encode were much
smaller in this sample. All six frames decoded and SQLite/run metadata both
recorded completed. This confirms the changed finalizer's real successful path,
but does not explain every slow frame in the earlier 30-frame run.

A separate four-frame diagnostic compared main/worker execution and a one-thread
worker after warm-up. One thread did not consistently improve inference; no
production thread setting was changed. Raw diagnostics remain under
`data/phase19-thread-probe.json` and `data/phase19-profile-result.json`.
The [PyTorch thread-control documentation](https://github.com/pytorch/pytorch/blob/main/torch/_torch_docs.py)
was consulted before the diagnostic. These tiny serial probes are not a model
benchmark or a statistically reliable optimization result.

Before claiming real-time readiness, repeat a longer controlled full-pipeline
run, separately record startup/per-frame stages, isolate competing load, compare
both model orders and report medians/tails plus CPU/RSS. Retain slow results.
Do not optimize by dropping recorded frames or changing quality/scoring silently.

## Software validation and open measurements

The post-fix suite passes 103 tests in 36.09 seconds. Bandit reports zero findings
and zero scan errors. Dependency compatibility checked all 66 packages. Across
this pass, 1,156 output frames were fully decoded: two 560-frame simulations,
the 30-frame smoke and six-frame profile. No fresh advisory scan was needed for
the unchanged dependency lock; earlier advisory results retain their limitations.

No accepted labelled real footage exists, so real detector/event precision,
recall, F1, false alerts/hour and occlusion/lighting quality are unavailable.
No physical camera is exposed. No GPU utilization result or comparative algorithm
superiority is established. No fine-tuning, quantization or speculative production
optimization was performed.
