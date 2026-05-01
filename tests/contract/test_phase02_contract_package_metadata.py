"""Package metadata checks for contracts package."""

from __future__ import annotations

from pathlib import Path
import re
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS_ROOT = ROOT / "packages" / "contracts"


class ContractPackageMetadataTests(unittest.TestCase):
    def test_contracts_pyproject_metadata(self) -> None:
        data = tomllib.loads((CONTRACTS_ROOT / "pyproject.toml").read_text(encoding="utf-8"))

        project = data["project"]
        self.assertEqual(project["name"], "vibe-catia-contracts")
        self.assertIn("version", project["dynamic"])
        self.assertTrue(any(dep.startswith("pydantic") for dep in project["dependencies"]))

        build = data["build-system"]
        self.assertEqual(build["build-backend"], "setuptools.build_meta")

    def test_contracts_version_file(self) -> None:
        value = (CONTRACTS_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(value, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
