"""Package metadata checks for worker protocol package."""

from __future__ import annotations

from pathlib import Path
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
PACKAGE_ROOT = ROOT / "packages" / "worker_protocol"


class WorkerProtocolPackageMetadataTests(unittest.TestCase):
    def test_worker_protocol_pyproject_metadata(self) -> None:
        data = tomllib.loads((PACKAGE_ROOT / "pyproject.toml").read_text(encoding="utf-8"))

        project = data["project"]
        self.assertEqual(project["name"], "vibe-catia-worker-protocol")
        self.assertIn("version", project["dynamic"])

        build = data["build-system"]
        self.assertEqual(build["build-backend"], "setuptools.build_meta")

    def test_worker_protocol_version_file(self) -> None:
        value = (PACKAGE_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(value, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
