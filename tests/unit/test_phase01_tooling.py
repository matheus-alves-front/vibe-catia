"""Phase 01 tooling checks for repository bootstrap."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[2]


class Phase01ToolingTests(unittest.TestCase):
    def test_tooling_configuration_check(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/ci/check_python_tooling.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        output = f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
        self.assertEqual(result.returncode, 0, output)


if __name__ == "__main__":
    unittest.main()
