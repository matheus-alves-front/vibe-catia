#!/usr/bin/env python3
"""Bootstrap local Python runtime for development and CI usage."""

from __future__ import annotations

from pathlib import Path
import argparse
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_VENV = ROOT / ".venv"

CORE_PACKAGES = [
    "pip>=26.0",
    "pydantic>=2.8,<3",
    "typing-extensions>=4.12",
]


def run(cmd: list[str]) -> None:
    printable = " ".join(shlex.quote(part) for part in cmd)
    print(f"RUN: {printable}")
    subprocess.run(cmd, cwd=ROOT, check=True)


def bootstrap_runtime(venv_path: Path, *, with_core_packages: bool) -> None:
    if not venv_path.exists():
        run([sys.executable, "-m", "virtualenv", str(venv_path)])
    else:
        print(f"INFO: existing virtualenv found at {venv_path}")

    python_bin = venv_path / "bin" / "python"
    run([str(python_bin), "-m", "pip", "--version"])

    if with_core_packages:
        run([str(python_bin), "-m", "pip", "install", *CORE_PACKAGES])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--venv-path", default=str(DEFAULT_VENV), help="virtualenv path")
    parser.add_argument(
        "--skip-core-packages",
        action="store_true",
        help="create/check virtualenv but skip core package install",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    venv_path = Path(args.venv_path)
    bootstrap_runtime(venv_path, with_core_packages=not args.skip_core_packages)
    print("OK: Python runtime bootstrap completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
