# Phase 14 — Video input and detection baseline

8 December 2026. Status: existing implementation reviewed and deterministic
tests passed; bounded real-model recheck is recorded in the final evaluation.

The input adapter accepts an explicit existing local video or nonnegative camera
index. Recorded timestamps use the source position where valid, then frame/FPS
fallback; missing usable timing requires an override. EOF ends a file rather than
replaying/reconnecting. Empty or invalid files fail explicitly. Capture closes on
normal completion and exceptions. Camera failure reports disconnected acquisition.

YoloTracker requires an existing local `.pt`, disables automatic install/download
behavior, finds its person class and passes consecutive frames to the integrated
tracker. Imports do not open sources or models. Overlay includes person box,
confidence and temporary ID; detection is not a claim about authorization/intent.

The existing CLI provides a `--max-frames` smoke bound and optional annotated MP4.
Fresh tests cover missing timing/override, invalid sources/weights, EOF, decoded
frame count/dimensions and released resources. The complete pre-integration suite
passed 100 tests. Earlier real-model smoke checks decoded the full 30-frame
output; a fresh check was started with this command:

```bash
.venv/bin/python -m bordershield run --video ../data/clips/vtest.avi --weights models/yolo26n.pt --zone config/zone.example.json --max-frames 30 --data-dir data/phase14-smoke
```

The final evaluation records its actual result and output decoding, rather than
assuming success from process launch or file existence. The source is general
surveillance footage for plumbing, not accepted representative border test data.
No detector precision/recall or physical-camera demonstration is established.
