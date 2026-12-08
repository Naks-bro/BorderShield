from time import sleep

import cv2
import numpy as np
import pytest

from bordershield.geometry import Zone
from bordershield.records import Track


@pytest.fixture
def zone():
    return Zone(((0.5, 0.1), (0.9, 0.1), (0.9, 0.9), (0.5, 0.9)))


@pytest.fixture
def clip(tmp_path):
    path = tmp_path / "test.avi"
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"MJPG"), 10, (160, 120))
    assert writer.isOpened()
    for i in range(12):
        writer.write(np.full((120, 160, 3), i * 10, np.uint8))
    writer.release()
    return path


class FakeTracker:
    instances = []

    def __init__(self, settings):
        self.index = 0
        self.closed = False
        self.resets = 0
        self.instances.append(self)

    def infer(self, image):
        sleep(0.01)
        x = 50 if self.index < 3 else 100
        self.index += 1
        return [Track(1, 0.9, (x - 5, 20, x + 5, 80))]

    def reset(self):
        self.resets += 1
        self.index = 0

    def close(self):
        self.closed = True
