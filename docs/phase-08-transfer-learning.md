# Phase 8 — Transfer learning decision

8 December 2026. Status: no training is justified or authorized for this baseline.

Pretrained weights supply learned visual features and a person class. Fine-tuning
would adjust those parameters using labelled target-domain examples; it would
not by itself repair geometry, tracker expiry, ID switches or event scoring.
The current application selects existing person detections and evaluates explicit
crossing rules. It does not contain a custom trained border-threat classifier.

There is currently no representative labelled training set or held-out quality
baseline showing a detector-specific gap. Unlabelled speed checks and synthetic
track tests cannot justify fine-tuning. No thermal, drone, weapon or additional
class training is part of the approved one-person-class milestone.

If future recordings demonstrate misses attributable to the detector, first
inspect camera framing, resolution, confidence and error categories. Then propose
dataset provenance, box annotations, independent recording-session splits,
training/validation protocol and a pretrained-versus-fine-tuned ablation.
Tune on development/validation only; evaluate once with frozen choices on held-out
recordings. Avoid augmented copies of the same scene leaking across splits.

The installed PyTorch is CPU-only. GPU training compatibility, training duration,
VRAM capacity and total annotation effort have not been measured. Do not promise
feasible training time based on physical GPU presence. Any later training requires
an approved dataset, baseline and resource plan before it begins.

Decision: retain pretrained selectable weights, perform no training/downloads,
and continue architecture and baseline validation. This is an engineering scope
decision consistent with earlier approval, not a scientific novelty claim.
