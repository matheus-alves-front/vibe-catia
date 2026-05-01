"""Replay fixture transport models."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from .artifact import ArtifactRef
from .base import ContractModel
from .versioning import CONTRACT_VERSION


class ReplayFixture(ContractModel):
    """Recorded request/response fixture for deterministic replay."""

    contract_version: str = CONTRACT_VERSION
    fixture_id: str
    scenario_id: str
    source_catia_release: str
    capability_profile_id: str
    operation: str
    recorded_at: datetime
    request_payload: dict[str, Any]
    response_payload: dict[str, Any]
    artifacts: list[ArtifactRef] = []
