"""Contract version metadata helpers."""

from __future__ import annotations

from typing import Tuple

from .base import ContractModel


CONTRACT_VERSION = "1.0.0"


class ContractVersionMetadata(ContractModel):
    """Semantic version metadata carried by transport contracts."""

    contract_version: str = CONTRACT_VERSION
    min_supported_version: str = CONTRACT_VERSION
    max_supported_version: str = CONTRACT_VERSION


def attach_contract_version(payload: dict[str, object]) -> dict[str, object]:
    """Attach canonical contract version to a payload dictionary."""
    out = dict(payload)
    out.setdefault("contract_version", CONTRACT_VERSION)
    return out


def parse_semver(version: str) -> Tuple[int, int, int]:
    """Parse semantic version string into integer tuple."""
    parts = version.split(".")
    if len(parts) != 3:
        raise ValueError(f"Invalid semantic version: {version}")
    major, minor, patch = parts
    return int(major), int(minor), int(patch)


def is_contract_version_supported(
    contract_version: str,
    *,
    min_supported: str,
    max_supported: str,
) -> bool:
    """Return whether a contract version is within inclusive supported range."""
    target = parse_semver(contract_version)
    min_v = parse_semver(min_supported)
    max_v = parse_semver(max_supported)
    return min_v <= target <= max_v


def is_backward_compatible_with_current(contract_version: str, *, current: str = CONTRACT_VERSION) -> bool:
    """Return whether contract version is backward-compatible with current version."""
    target = parse_semver(contract_version)
    current_v = parse_semver(current)
    return target[0] == current_v[0] and target <= current_v
