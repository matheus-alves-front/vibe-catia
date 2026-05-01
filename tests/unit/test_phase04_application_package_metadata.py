"""Package metadata checks for application package."""

from __future__ import annotations

from pathlib import Path
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
APPLICATION_ROOT = ROOT / "packages" / "application"


class ApplicationPackageMetadataTests(unittest.TestCase):
    def test_application_pyproject_metadata(self) -> None:
        data = tomllib.loads((APPLICATION_ROOT / "pyproject.toml").read_text(encoding="utf-8"))

        project = data["project"]
        self.assertEqual(project["name"], "vibe-catia-application")
        self.assertIn("version", project["dynamic"])
        self.assertTrue(any(dep.startswith("vibe-catia-domain") for dep in project["dependencies"]))

        build = data["build-system"]
        self.assertEqual(build["build-backend"], "setuptools.build_meta")

    def test_application_version_file(self) -> None:
        value = (APPLICATION_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(value, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
