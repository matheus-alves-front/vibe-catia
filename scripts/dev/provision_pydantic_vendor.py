#!/usr/bin/env python3
"""Provision local vendor fallback for pydantic from Debian packages."""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
VENDOR_ROOT = ROOT / ".vendor" / "pydantic_deb"
EXTRACTED = VENDOR_ROOT / "extracted"
DIST = EXTRACTED / "usr" / "lib" / "python3" / "dist-packages"


def run(cmd: list[str], cwd: Path) -> None:
    subprocess.run(cmd, cwd=cwd, check=True)


def main() -> int:
    if (DIST / "pydantic").exists():
        print(f"OK: existing pydantic vendor fallback found at {DIST}")
        return 0

    VENDOR_ROOT.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="pydantic_vendor_") as tmp_dir:
        tmp = Path(tmp_dir)
        run(["apt-get", "download", "python3-pydantic", "python3-typing-extensions"], cwd=tmp)

        EXTRACTED.mkdir(parents=True, exist_ok=True)
        for deb in sorted(tmp.glob("*.deb")):
            run(["dpkg-deb", "-x", str(deb), str(EXTRACTED)], cwd=tmp)

    if not (DIST / "pydantic").exists():
        raise SystemExit("ERROR: pydantic package not found after extraction")

    print(f"OK: pydantic vendor fallback provisioned at {DIST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
