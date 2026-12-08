from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
from time import perf_counter

from .records import Settings, utc_now
from .vision import VideoInput, YoloTracker


def checksum(path: str) -> str:
    digest = sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def compare_models(video: str, weights: list[str], frames: int = 100, warmup: int = 3,
                   image_size: int = 320, confidence: float = 0.35, device: str = "cpu",
                   fps: float | None = None, cpu_threads: int = 2) -> dict:
    import psutil

    if frames < 1 or warmup < 0:
        raise ValueError("Frames must be positive and warmup nonnegative")
    process = psutil.Process()
    results = []
    for weight in weights:
        settings = Settings(video, weight, image_size=image_size, confidence=confidence,
                            device=device, fps_override=fps, cpu_threads=cpu_threads)
        source = tracker = None
        try:
            tracker = YoloTracker(settings)
            source = VideoInput(video, fps)
            first = source.read()
            if first is None:
                raise ValueError("Empty comparison clip")
            for _ in range(warmup):
                tracker.infer(first.image)
            tracker.reset()
            source.close()
            source = VideoInput(video, fps)
            inference_time = 0.0
            count = detections = 0
            peak_rss = process.memory_info().rss
            cpu_before = process.cpu_times()
            started = perf_counter()
            while count < frames:
                frame = source.read()
                if frame is None:
                    break
                before = perf_counter()
                observations = tracker.infer(frame.image)
                inference_time += perf_counter() - before
                detections += len(observations)
                count += 1
                peak_rss = max(peak_rss, process.memory_info().rss)
            elapsed = perf_counter() - started
            cpu_after = process.cpu_times()
            results.append({"weights": str(Path(weight).resolve()), "sha256": checksum(weight),
                            "settings": asdict(settings), "frames": count,
                            "inference_seconds": inference_time,
                            "inference_fps": count / max(inference_time, 1e-9),
                            "elapsed_seconds": elapsed, "pipeline_fps": count / max(elapsed, 1e-9),
                            "cpu_seconds": cpu_after.user + cpu_after.system - cpu_before.user - cpu_before.system,
                            "peak_process_rss_mb": peak_rss / 1024**2,
                            "tracked_observations": detections})
        finally:
            if source:
                source.close()
            if tracker:
                tracker.close()
    return {"schema_version": 1, "created_at": utc_now(), "video_sha256": checksum(video),
            "warmup_frames": warmup, "results": results,
            "evaluation": "Unlabelled speed/resource smoke check; no accuracy ranking. RSS includes shared process allocations."}
