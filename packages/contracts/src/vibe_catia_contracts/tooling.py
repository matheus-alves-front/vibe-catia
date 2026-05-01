"""MCP tool request/response/error envelopes."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from .artifact import ArtifactRef
from .base import ContractModel
from .enums import ErrorDomain, RiskClass, SourceLayer, ToolDomain
from .versioning import CONTRACT_VERSION


class ToolError(ContractModel):
    """Machine-readable error envelope for tool responses."""

    contract_version: str = CONTRACT_VERSION
    code: str
    message: str
    domain: ErrorDomain
    retryable: bool
    source_layer: SourceLayer
    correlation_id: str
    details: dict[str, Any] = {}


class ToolRequest(ContractModel):
    """Canonical tool input envelope."""

    contract_version: str = CONTRACT_VERSION
    tool_name: str
    tool_version: str
    tool_domain: ToolDomain
    risk_class: RiskClass
    correlation_id: str
    requested_at: datetime
    dry_run: bool
    capability_dependencies: list[str] = []
    payload: dict[str, Any] = {}


class ToolResponse(ContractModel):
    """Canonical tool output envelope."""

    contract_version: str = CONTRACT_VERSION
    tool_name: str
    tool_version: str
    correlation_id: str
    succeeded: bool
    completed_at: datetime
    result: dict[str, Any] = {}
    artifacts: list[ArtifactRef] = []
    warnings: list[str] = []
    error: Optional[ToolError] = None
