#!/usr/bin/env python3
"""Run Windows-focused validation checks for COM-worker readiness."""

from __future__ import annotations

from pathlib import Path
import platform
import re
import subprocess
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[2]


def _validate_windows_dependency_group() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    opt_deps = pyproject.get("project", {}).get("optional-dependencies", {})
    windows_group = opt_deps.get("windows-com")
    if not isinstance(windows_group, list) or not windows_group:
        raise SystemExit("ERROR: missing optional dependency group 'windows-com'")

    match = any(re.search(r"pywin32", dep) and "platform_system == 'Windows'" in dep for dep in windows_group)
    if not match:
        raise SystemExit("ERROR: windows-com group must pin pywin32 with Windows marker")


def _run_python_script(relative_path: str) -> None:
    result = subprocess.run(
        [sys.executable, relative_path],
        cwd=ROOT,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> int:
    _validate_windows_dependency_group()

    if platform.system() != "Windows":
        print("SKIP: Windows runtime checks skipped on non-Windows host.")
        return 0

    # On Windows hosts, validate pywin32 runtime availability.
    try:
        import pythoncom  # type: ignore  # pragma: no cover
        import win32com.client  # type: ignore  # pragma: no cover
    except Exception as exc:  # pragma: no cover
        raise SystemExit(f"ERROR: pywin32 import failed on Windows host: {exc}") from exc

    _run_python_script("scripts/ci/check_python_tooling.py")
    print("OK: Windows COM validation completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
