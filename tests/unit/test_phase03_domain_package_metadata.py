"""Package metadata checks for domain package."""

from __future__ import annotations

from pathlib import Path
import re
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
DOMAIN_ROOT = ROOT / "packages" / "domain"


class DomainPackageMetadataTests(unittest.TestCase):
    def test_domain_pyproject_metadata(self) -> None:
        data = tomllib.loads((DOMAIN_ROOT / "pyproject.toml").read_text(encoding="utf-8"))

        project = data["project"]
        self.assertEqual(project["name"], "vibe-catia-domain")
        self.assertIn("version", project["dynamic"])
        self.assertEqual(project["dependencies"], [])

        build = data["build-system"]
        self.assertEqual(build["build-backend"], "setuptools.build_meta")

    def test_domain_version_file(self) -> None:
        value = (DOMAIN_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(value, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
