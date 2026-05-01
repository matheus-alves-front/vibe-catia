#!/usr/bin/env python3
"""Environment loading helpers with explicit overlay precedence."""

from __future__ import annotations

from pathlib import Path
import os
from typing import Mapping


def _parse_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()

    return values


def load_environment(
    keys: list[str],
    *,
    package_defaults: Mapping[str, str] | None = None,
    repo_defaults_file: Path | None = None,
    deployment_file: Path | None = None,
) -> dict[str, str]:
    """Resolve environment values using configured precedence.

    Precedence order:
    1. process environment variables
    2. deployment override file
    3. repository defaults file
    4. package defaults mapping
    """
    package_defaults_dict = dict(package_defaults or {})
    repo_defaults = _parse_env_file(repo_defaults_file) if repo_defaults_file else {}
    deployment_defaults = _parse_env_file(deployment_file) if deployment_file else {}

    resolved: dict[str, str] = {}
    for key in keys:
        if key in os.environ:
            resolved[key] = os.environ[key]
        elif key in deployment_defaults:
            resolved[key] = deployment_defaults[key]
        elif key in repo_defaults:
            resolved[key] = repo_defaults[key]
        elif key in package_defaults_dict:
            resolved[key] = package_defaults_dict[key]

    return resolved


if __name__ == "__main__":
    REQUIRED = [
        "VIBE_CATIA_ENV",
        "VIBE_CATIA_LOG_LEVEL",
        "VIBE_CATIA_ARTIFACT_ROOT",
        "VIBE_CATIA_REPLAY_ROOT",
        "VIBE_CATIA_WORKER_MODE",
    ]
    repo_file = Path(".env.example")
    current = load_environment(REQUIRED, repo_defaults_file=repo_file)
    for key in REQUIRED:
        print(f"{key}={current.get(key, '')}")
