import json

import pytest

from bordershield.cli import main
from bordershield.geometry import MAX_ZONE_BYTES, Zone
from bordershield.storage import EventRepository


@pytest.mark.parametrize("payload", [None, [], 1, {}, {"vertices": None},
    {"vertices": [1, 2, 3]}, {"vertices": ["00", "10", "11"]},
    {"vertices": [[False, 0], [1, 0], [1, 1]]},
    {"vertices": [[10**500, 0], [1, 0], [1, 1]]},
    {"vertices": [[0, 0], [1, 0], [1, 1]], "zone_id": None},
    {"vertices": [[0, 0]] * 65}])
def test_malformed_zone_is_rejected_cleanly(tmp_path, payload):
    path = tmp_path / "zone.json"
    path.write_text(json.dumps(payload))
    with pytest.raises(ValueError):
        Zone.load(path)


def test_oversized_zone_is_rejected_before_parsing(tmp_path):
    path = tmp_path / "zone.json"
    path.write_bytes(b" " * (MAX_ZONE_BYTES + 1))
    with pytest.raises(ValueError, match="64 KiB"):
        Zone.load(path)


def test_benchmark_cannot_overwrite_inputs(tmp_path, monkeypatch):
    existing = tmp_path / "video.mp4"
    existing.write_bytes(b"original footage")
    def should_not_run(*args):
        pytest.fail("Benchmark must reject output before loading or processing inputs")
    monkeypatch.setattr("bordershield.benchmark.compare_models", should_not_run)
    with pytest.raises(SystemExit) as exc:
        main(["compare", "--video", str(existing), "--weights", "model.pt", "--output", str(existing)])
    assert exc.value.code == 2
    assert existing.read_bytes() == b"original footage"


def test_sql_filter_values_are_parameters(tmp_path):
    repo = EventRepository(tmp_path)
    repo.create_session("original", {})
    assert repo.events(session_id="' OR 1=1; DROP TABLE sessions;--") == []
    assert repo.events(event_ids=["'); DROP TABLE events;--"]) == []
    assert len(repo.sessions()) == 1


def test_evidence_symlink_cannot_escape_storage_root(tmp_path):
    root = tmp_path / "store"
    outside = tmp_path / "outside"
    outside.mkdir()
    repo = EventRepository(root)
    (root / "escape").symlink_to(outside, target_is_directory=True)
    with pytest.raises(ValueError, match="escapes"):
        repo.evidence_path("escape/private.jpg")
