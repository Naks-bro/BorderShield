import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .geometry import Zone
from .records import Settings


def parser():
    root = argparse.ArgumentParser(description="BorderShield offline perimeter assessment")
    commands = root.add_subparsers(dest="command", required=True)
    simulation = commands.add_parser("simulate", help="Replay synthetic tracks with known crossings and injected failures")
    simulation.add_argument("--output-dir", help="Fresh output directory; default is a unique directory under data/simulations")
    simulation.add_argument("--baseline", action="store_true", help="Disable continuity recovery for comparison")
    run = commands.add_parser("run", help="Process a local clip or camera")
    source = run.add_mutually_exclusive_group(required=True)
    source.add_argument("--video")
    source.add_argument("--camera", type=int)
    run.add_argument("--weights", required=True, help="Existing local .pt weights")
    run.add_argument("--zone", required=True, help="JSON polygon configuration")
    run.add_argument("--data-dir", default="data")
    run.add_argument("--confidence", type=float, default=0.35)
    run.add_argument("--image-size", type=int, default=320)
    run.add_argument("--cpu-threads", type=int, default=2)
    run.add_argument("--device", default="cpu")
    run.add_argument("--fps", type=float)
    run.add_argument("--boundary-margin", type=float, default=0.005)
    run.add_argument("--track-expiry", type=float, default=1.0)
    run.add_argument("--recovery-seconds", type=float, default=3.0, help="Continuity window; 0 disables recovery")
    run.add_argument("--recovery-speed", type=float, default=0.75, help="Recovery motion in image short-sides per second")
    run.add_argument("--recovery-distance", type=float, default=0.6, help="Maximum recovery distance in image short-sides")
    run.add_argument("--max-frames", type=int)
    run.add_argument("--no-video", action="store_true")
    export = commands.add_parser("export", help="Export persisted event JSON")
    export.add_argument("--data-dir", default="data")
    export.add_argument("--session")
    export.add_argument("--event", action="append", dest="event_ids")
    compare = commands.add_parser("compare", help="Compare local models on identical unlabelled footage")
    compare.add_argument("--video", required=True)
    compare.add_argument("--weights", nargs="+", required=True)
    compare.add_argument("--frames", type=int, default=100)
    compare.add_argument("--warmup", type=int, default=3)
    compare.add_argument("--image-size", type=int, default=320)
    compare.add_argument("--cpu-threads", type=int, default=2)
    compare.add_argument("--confidence", type=float, default=0.35)
    compare.add_argument("--device", default="cpu")
    compare.add_argument("--fps", type=float)
    compare.add_argument("--output", required=True)
    return root


def main(argv=None) -> int:
    arguments = parser()
    args = arguments.parse_args(argv)
    try:
        if args.command == "simulate":
            from .simulation import run_simulation

            report = run_simulation(args.output_dir, recovery_seconds=0 if args.baseline else 3.0)
            print(json.dumps(report, indent=2))
            return 0 if report["summary"]["policy_checks_passed"] == report["summary"]["scenario_count"] else 1
        if args.command == "export":
            from .storage import EventRepository

            print(EventRepository(args.data_dir).export(args.session, args.event_ids))
            return 0
        if args.command == "compare":
            from .benchmark import compare_models

            output = Path(args.output)
            if output.exists():
                raise FileExistsError("Benchmark output already exists; choose a new output filename")
            report = compare_models(args.video, args.weights, args.frames, args.warmup,
                                    args.image_size, args.confidence, args.device, args.fps, args.cpu_threads)
            with output.open("x", encoding="utf-8") as handle:
                handle.write(json.dumps(report, indent=2))
            print(json.dumps(report, indent=2))
            return 0
        from .controller import SessionController

        settings = Settings(source=args.camera if args.camera is not None else args.video,
                            weights=args.weights, data_dir=args.data_dir, confidence=args.confidence,
                            image_size=args.image_size, device=args.device, fps_override=args.fps,
                            boundary_margin=args.boundary_margin, track_expiry=args.track_expiry,
                            recovery_seconds=args.recovery_seconds, recovery_speed=args.recovery_speed,
                            recovery_distance=args.recovery_distance,
                            max_frames=args.max_frames, save_video=not args.no_video,
                            cpu_threads=args.cpu_threads)
        controller = SessionController(settings, Zone.load(args.zone))
        controller.start()
        try:
            status = controller.wait()
        except KeyboardInterrupt:
            controller.stop()
            status = controller.wait()
        print(json.dumps(asdict(status), indent=2))
        return 1 if status.state == "failed" else 0
    except (ValueError, OSError, KeyError, RuntimeError) as exc:
        arguments.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
