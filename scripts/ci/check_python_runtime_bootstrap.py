#!/usr/bin/env python3
"""Validate local Python runtime bootstrap status."""

from __future__ import annotations

from pathlib import Path
import shlex
import subprocess

ROOT = Path(__file__).resolve().parents[2]
VENV_PYTHON = ROOT / ".venv" / "bin" / "python"


def run(cmd: list[str]) -> None:
    printable = " ".join(shlex.quote(part) for part in cmd)
    print(f"RUN: {printable}")
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False)
    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)
        raise SystemExit(result.returncode)


def main() -> int:
    if not VENV_PYTHON.exists():
        raise SystemExit("ERROR: missing .venv runtime. Run scripts/dev/bootstrap_python_runtime.py")

    run([str(VENV_PYTHON), "-m", "pip", "--version"])
    run(
        [
            str(VENV_PYTHON),
            "-c",
            (
                "import pydantic,typing_extensions;"
                "print('pydantic', pydantic.__version__);"
                "print('typing_extensions_ok')"
            ),
        ]
    )

    print("OK: Python runtime bootstrap check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
