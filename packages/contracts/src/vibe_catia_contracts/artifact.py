"""Artifact reference transport models."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from .base import ContractModel
from .enums import ArtifactClass
from .versioning import CONTRACT_VERSION


class ArtifactRef(ContractModel):
    """Reference to a generated or consumed artifact."""

    contract_version: str = CONTRACT_VERSION
    artifact_id: str
    artifact_class: ArtifactClass
    path: str
    media_type: str
    created_at: datetime
    correlation_id: str
    size_bytes: Optional[int] = None
    sha256: Optional[str] = None
