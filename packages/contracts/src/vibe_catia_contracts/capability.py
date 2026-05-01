"""Capability profile contract models."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from .base import ContractModel
from .versioning import CONTRACT_VERSION


class CapabilityAvailability(ContractModel):
    """Availability state for a single capability dimension."""

    supported_by_product: bool
    available_on_host: bool
    usable_in_session: bool
    reason: Optional[str] = None


class CapabilityProfile(ContractModel):
    """Normalized capability snapshot for active runtime."""

    contract_version: str = CONTRACT_VERSION
    profile_id: str
    catia_release: str
    worker_version: str
    discovered_at: datetime
    workbenches: dict[str, CapabilityAvailability]
    export_formats: dict[str, CapabilityAvailability]
    macros: dict[str, CapabilityAvailability]
    plugin_capabilities: dict[str, CapabilityAvailability]
    policy_restrictions: list[str] = []
