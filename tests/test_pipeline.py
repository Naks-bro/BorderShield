import json
from pathlib import Path
from time import monotonic, sleep

import cv2
import numpy as np
import pytest

from bordershield.controller import ACTIVE, SessionController
from bordershield.records import Frame, Settings
from bordershield.storage import EventRepository
from bordershield.vision import VideoInput, YoloTracker
from conftest import FakeTracker


def await_state(controller, expected):
    deadline = monotonic() + 5
    while monotonic() < deadline:
        status = controller.snapshot()[0]
        if status.state in expected:
            return status
        sleep(.01)
    pytest.fail(f"Timed out waiting for {expected}: {controller.snapshot()[0]}")


def test_full_clip_events_video_metadata(clip, tmp_path, zone):
    settings = Settings(str(clip), "fake.pt", str(tmp_path / "data"))
    controller = SessionController(settings, zone, tracker_factory=FakeTracker)
    controller.start()
    status = controller.wait(10)
    assert status.state == "completed", status.last_error
    assert status.frames == 12
    assert status.events == 1
    assert FakeTracker.instances[-1].closed
    repo = EventRepository(settings.data_dir)
    assert len(repo.events()) == 1
    root = repo.root / "sessions" / status.session_id
    cap = cv2.VideoCapture(str(root / "annotated.mp4"))
    decoded = 0
    while True:
        ok, image = cap.read()
        if not ok:
            break
        assert image.shape == (120, 160, 3)
        decoded += 1
    assert decoded == 12
    assert cap.get(cv2.CAP_PROP_FPS) == pytest.approx(10)
    cap.release()
    metadata = json.loads((root / "run.json").read_text())
    assert metadata["result"]["frames"] == decoded
    assert metadata["dimensions"] == [160, 120]
    assert metadata["output_fps"] == 10
    # A second session starts from scratch, including the fake tracker.
    second = SessionController(settings, zone, tracker_factory=FakeTracker)
    second.start()
    assert second.wait(10).events == 1
    assert second.status.session_id != status.session_id
    assert len(repo.events()) == 2


def test_video_timing_and_eof(clip):
    source = VideoInput(str(clip))
    times = []
    try:
        while (frame := source.read()) is not None:
            times.append(frame.source_time)
        assert source.read() is None
    finally:
        source.close()
    assert times == pytest.approx([i / 10 for i in range(12)])
    assert source.closed


@pytest.mark.parametrize("failure", ["metadata", "session_result", "both"])
def test_finalization_failures_preserve_events_and_report_failure(clip, tmp_path, zone, monkeypatch, failure):
    original_write = Path.write_text
    if failure in {"metadata", "both"}:
        def fail_metadata(path, *args, **kwargs):
            if path.name == "run.json":
                raise OSError("metadata disk unavailable")
            return original_write(path, *args, **kwargs)
        monkeypatch.setattr(Path, "write_text", fail_metadata)
    if failure in {"session_result", "both"}:
        def fail_session_result(*args):
            raise OSError("session database unavailable")
        monkeypatch.setattr(EventRepository, "finish_session", fail_session_result)
    controller = SessionController(Settings(str(clip), "fake.pt", str(tmp_path), save_video=False),
                                   zone, tracker_factory=FakeTracker)
    controller.start()
    status = controller.wait(5)
    assert status.state == "failed"
    assert status.last_error
    assert controller.stop()
    assert FakeTracker.instances[-1].closed
    repository = EventRepository(tmp_path)
    events = repository.events(status.session_id)
    assert len(events) == 1
    assert cv2.imread(str(repository.evidence_path(events[0]["snapshot"]))) is not None
    stored = repository.sessions()[0]
    if failure == "metadata":
        assert stored["state"] == "failed"
        assert stored["details"]["result"]["last_error"] == status.last_error
    elif failure == "session_result":
        metadata = json.loads((tmp_path / "sessions" / status.session_id / "run.json").read_text())
        assert metadata["result"]["state"] == "failed"
        assert metadata["result"]["last_error"] == status.last_error
        # An unavailable database cannot be updated, so never claim completion there.
        assert stored["state"] == "starting"
    else:
        assert "metadata disk unavailable" in status.last_error
        assert "session database unavailable" in status.last_error


def test_pause_stop_no_skipped_file_frames(clip, tmp_path, zone):
    controller = SessionController(Settings(str(clip), "fake.pt", str(tmp_path), save_video=False),
                                   zone, tracker_factory=FakeTracker)
    controller.start()
    await_state(controller, {"running"})
    controller.pause()
    status = await_state(controller, {"paused"})
    sleep(.08)
    assert controller.snapshot()[0].frames == status.frames
    controller.resume()
    assert controller.wait(5).frames == 12
    assert controller.stop()
    with pytest.raises(RuntimeError):
        controller.start()


@pytest.mark.parametrize("failure", ["inference", "snapshot", "database"])
def test_failures_stop_and_release(clip, tmp_path, zone, monkeypatch, failure):
    class FailingTracker(FakeTracker):
        def infer(self, image):
            if failure == "inference" and self.index >= 5:
                raise RuntimeError("inference failed")
            return super().infer(image)
    if failure == "snapshot":
        monkeypatch.setattr(cv2, "imwrite", lambda *a: False)
    if failure == "database":
        def fail(*a):
            raise OSError("database unavailable")
        monkeypatch.setattr(EventRepository, "insert", fail)
    controller = SessionController(Settings(str(clip), "fake.pt", str(tmp_path), save_video=False),
                                   zone, tracker_factory=FailingTracker)
    controller.start()
    status = controller.wait(5)
    assert status.state == "failed"
    assert status.last_error
    assert FakeTracker.instances[-1].closed
    assert controller.stop()
    assert len(EventRepository(tmp_path).events()) == (1 if failure == "inference" else 0)


def test_invalid_local_weights_and_source(tmp_path, zone):
    with pytest.raises(FileNotFoundError):
        YoloTracker(Settings("missing.avi", "missing.pt"))
    with pytest.raises(FileNotFoundError):
        VideoInput("missing.avi")
    controller = SessionController(Settings("missing.avi", "missing.pt", str(tmp_path)), zone)
    controller.start()
    assert controller.wait(5).state == "failed"


class FakeCamera:
    instances = []

    def __init__(self, source, fps):
        self.fps = 10
        self.closed = False
        self.index = 0
        self.instances.append(self)

    def read(self):
        sleep(.02)
        frame = Frame(self.index, self.index / 10, "test", np.zeros((120, 160, 3), np.uint8))
        self.index += 1
        return frame

    def close(self):
        self.closed = True


def test_camera_pause_releases_resume_resets_and_stop(tmp_path, zone):
    controller = SessionController(Settings(0, "fake.pt", str(tmp_path), save_video=False), zone,
                                   source_factory=FakeCamera, tracker_factory=FakeTracker)
    controller.start()
    await_state(controller, {"running"})
    controller.pause()
    await_state(controller, {"paused"})
    assert FakeCamera.instances[-1].closed
    controller.resume()
    await_state(controller, {"running"})
    sleep(.1)
    assert FakeTracker.instances[-1].resets == 1
    assert controller.stop(5)
    assert controller.snapshot()[0].state == "stopped"
    assert FakeCamera.instances[-1].closed


def test_unattended_ui_lease_stops_worker(tmp_path, zone):
    controller = SessionController(Settings(0, "fake.pt", str(tmp_path), save_video=False), zone,
                                   source_factory=FakeCamera, tracker_factory=FakeTracker, lease_seconds=.1)
    controller.start()
    assert controller.wait(5).state == "stopped"
    assert FakeCamera.instances[-1].closed
