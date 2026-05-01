#!/usr/bin/env python3
"""Run Linux-safe validation checks for the repository."""

from __future__ import annotations

from pathlib import Path
import os
import shlex
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]

MANDATORY_COMMANDS = [
    [sys.executable, "scripts/ci/check_repo_structure.py"],
    [sys.executable, "scripts/ci/check_traceability.py"],
    [sys.executable, "scripts/ci/check_python_tooling.py"],
    [sys.executable, "scripts/dev/validate_codex_assets.py"],
    [
        sys.executable,
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests/unit",
        "-p",
        "test_phase0*.py",
    ],
]

OPTIONAL_COMMANDS = [
    ["ruff", "check", "."],
    ["mypy", "."],
    ["pytest", "-q"],
    ["pre-commit", "run", "--all-files"],
]


def run_command(cmd: list[str]) -> int:
    printable = " ".join(shlex.quote(part) for part in cmd)
    print(f"RUN: {printable}")
    result = subprocess.run(cmd, cwd=ROOT, text=True, check=False)
    return result.returncode


def main() -> int:
    strict = os.getenv("VIBE_CATIA_STRICT_TOOLING", "0") == "1"

    for cmd in MANDATORY_COMMANDS:
        rc = run_command(cmd)
        if rc != 0:
            print(f"FAIL: mandatory command failed with code {rc}")
            return rc

    for cmd in OPTIONAL_COMMANDS:
        tool = cmd[0]
        if shutil.which(tool) is None:
            message = f"SKIP: optional tool not available: {tool}"
            if strict:
                print(f"FAIL: {message}")
                return 2
            print(message)
            continue

        rc = run_command(cmd)
        if rc != 0:
            if strict:
                print(f"FAIL: optional command failed with code {rc}")
                return rc
            print(f"WARN: optional command failed with code {rc}")

    print("OK: Linux-safe validation completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
