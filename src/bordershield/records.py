from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from math import isfinite
from typing import Any
from uuid import uuid4

Point = tuple[float, float]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True)
class Frame:
    index: int
    source_time: float
    captured_at: str
    image: Any = field(repr=False, compare=False)


@dataclass(frozen=True)
class Track:
    track_id: int
    confidence: float
    box: tuple[float, float, float, float]

    def __post_init__(self):
        x1, y1, x2, y2 = self.box
        if (self.track_id < 0 or not all(isfinite(x) for x in (*self.box, self.confidence))
                or x2 <= x1 or y2 <= y1 or not 0 <= self.confidence <= 1):
            raise ValueError("Invalid tracked person observation")


@dataclass(frozen=True)
class Event:
    session_id: str
    source_time: float
    track_id: int
    zone_id: str
    confidence: float
    position: Point
    frame_index: int
    event_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: str = field(default_factory=utc_now)
    event_type: str = "zone_entry"
    explanation: str = "Person entered restricted zone (outside-to-inside transition)."
    snapshot: str | None = None
    schema_version: int = 2
    continuity: dict | None = None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class Settings:
    source: str | int
    weights: str
    data_dir: str = "data"
    confidence: float = 0.35
    image_size: int = 320
    device: str = "cpu"
    fps_override: float | None = None
    boundary_margin: float = 0.005
    track_expiry: float = 1.0
    max_frames: int | None = None
    save_video: bool = True
    recovery_seconds: float = 3.0
    recovery_speed: float = 0.75
    recovery_distance: float = 0.6
    cpu_threads: int = 2

    def __post_init__(self):
        if type(self.cpu_threads) is not int or not 1 <= self.cpu_threads <= 32:
            raise ValueError("CPU threads must be an integer from 1 to 32")
        if not 0 < self.confidence <= 1:
            raise ValueError("Confidence must be in (0, 1]")
        if self.image_size < 32 or self.image_size % 32:
            raise ValueError("Image size must be a positive multiple of 32")
        if not isfinite(self.boundary_margin) or not 0 <= self.boundary_margin < 0.5:
            raise ValueError("Invalid boundary margin")
        if not isfinite(self.track_expiry) or self.track_expiry <= 0:
            raise ValueError("Track expiry must be positive")
        if not isfinite(self.recovery_seconds) or self.recovery_seconds < 0:
            raise ValueError("Recovery window must be nonnegative (0 disables recovery)")
        if any(not isfinite(value) or value <= 0 for value in (self.recovery_speed, self.recovery_distance)):
            raise ValueError("Recovery speed and distance must be positive")
        if self.fps_override is not None and (
                not isfinite(self.fps_override) or self.fps_override <= 0):
            raise ValueError("FPS override must be positive")
        if self.max_frames is not None and self.max_frames < 1:
            raise ValueError("Frame limit must be positive")
        if isinstance(self.source, int) and self.source < 0:
            raise ValueError("Camera index must be nonnegative")


@dataclass
class Status:
    session_id: str
    state: str = "idle"
    frames: int = 0
    events: int = 0
    processing_fps: float = 0.0
    elapsed: float = 0.0
    cpu_percent: float = 0.0
    ram_mb: float = 0.0
    last_error: str | None = None
    latest_event: dict | None = None
    phase: str = "Idle"
    startup_seconds: float = 0.0
    frame_latency_ms: float = 0.0
    source_fps: float | None = None
