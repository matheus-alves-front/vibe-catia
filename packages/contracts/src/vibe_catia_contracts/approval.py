"""Approval workflow transport models."""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from .artifact import ArtifactRef
from .base import ContractModel
from .enums import RiskClass
from .versioning import CONTRACT_VERSION


class ApprovalDecisionType(str, Enum):
    """Supported approval outcomes for guarded operations."""

    APPROVE = "approve"
    REJECT = "reject"
    REQUEST_MODIFICATION = "request_modification"


class ApprovalRequest(ContractModel):
    """Approval request payload for guarded writes."""

    contract_version: str = CONTRACT_VERSION
    request_id: str
    correlation_id: str
    requested_at: datetime
    requested_by: str
    risk_class: RiskClass
    proposed_actions: list[str]
    affected_files: list[str]
    backup_artifacts: list[ArtifactRef] = []
    notes: Optional[str] = None


class ApprovalDecision(ContractModel):
    """Approval decision payload bound to an approval request."""

    contract_version: str = CONTRACT_VERSION
    request_id: str
    correlation_id: str
    decided_at: datetime
    decided_by: str
    decision: ApprovalDecisionType
    reason: Optional[str] = None
