"""Phase 00 governance checks for repository bootstrap."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[2]


class Phase00GovernanceTests(unittest.TestCase):
    def _run(self, relative_cmd: list[str]) -> None:
        result = subprocess.run(
            relative_cmd,
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        output = f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
        self.assertEqual(result.returncode, 0, output)

    def test_structure_check(self) -> None:
        self._run([sys.executable, "scripts/ci/check_repo_structure.py"])

    def test_traceability_check(self) -> None:
        self._run([sys.executable, "scripts/ci/check_traceability.py"])

    def test_codex_assets_check(self) -> None:
        self._run([sys.executable, "scripts/dev/validate_codex_assets.py"])


if __name__ == "__main__":
    unittest.main()
