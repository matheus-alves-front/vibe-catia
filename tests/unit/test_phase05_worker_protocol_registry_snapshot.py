"""Registry snapshot tests for worker operation catalog."""

from __future__ import annotations

from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
WORKER_PROTOCOL_SRC = ROOT / "packages" / "worker_protocol" / "src"
if str(WORKER_PROTOCOL_SRC) not in sys.path:
    sys.path.insert(0, str(WORKER_PROTOCOL_SRC))

from vibe_catia_worker_protocol import build_default_worker_operation_registry  # noqa: E402

SNAPSHOT_PATH = (
    ROOT
    / "tests"
    / "unit"
    / "fixtures"
    / "phase05_worker_operation_registry_snapshot.json"
)


class WorkerProtocolRegistrySnapshotTests(unittest.TestCase):
    def test_registry_snapshot_matches_expected_payload(self) -> None:
        expected = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
        actual = build_default_worker_operation_registry().snapshot_for_json()
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
