# Phase 13 — Development environment

8 December 2026. Status: existing isolated CPU environment verified; no prototype
environment or system configuration changed.

The repository `.venv` runs Python 3.14.10 on Omarchy Linux x86-64. Installed
versions: Torch 2.14.1+cpu, torchvision 0.29.1+cpu, Ultralytics 8.4.173,
OpenCV 5.0.0.93, Streamlit 1.68.0, psutil 7.2.2, lap 0.5.13, pytest 9.1.1.
The CPU lock and project metadata already pin the application environment.

Fresh checks: both local model checkpoints loaded through YoloTracker;
`uv pip check --python .venv/bin/python` reported all 66 installed packages
compatible; CLI help works; the full suite passed 100 tests in 40.04 seconds
before later integration changes. Tracker behavior is covered by fake and actual
video execution; API compatibility is not inferred merely from package imports.

Reproduce from the confirmed repository using the README:

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements-cpu.lock
.venv/bin/python -m pip install --no-deps -e .
.venv/bin/python -m pytest -q
.venv/bin/python -m streamlit run src/bordershield/app.py
```

Setup may need network access to install dependencies and obtain trusted weights.
Monitoring accepts explicit local weights and must not download them at start.
Do not execute untrusted `.pt` files. Ignore `.venv`, weights, recordings, SQLite
and generated evidence; no credentials belong in Git.

The physical GTX 1050 Ti Mobile is visible on PCI, but installed Torch has no
CUDA build and reports GPU unavailable. No driver/CUDA changes were attempted.
No `/dev/video*` is exposed in this environment. Physical camera, GPU, Windows
and other-platform validation remain open, not failed tests of the CPU baseline.

Security results from the earlier precommit audit are historical, not freshly
rerun here: Bandit reported no findings; dependency advisory/secret checks found
none within their documented scope. Any later source changes require relevant
tests and a focused review; this record is not a blanket security guarantee.
