"""Worker transport contract models."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from .base import ContractModel
from .enums import JobState
from .tooling import ToolError
from .versioning import CONTRACT_VERSION


class WorkerContext(ContractModel):
    """Execution context attached to worker operations."""

    contract_version: str = CONTRACT_VERSION
    correlation_id: str
    requested_by: str
    job_id: Optional[str] = None
    job_item_id: Optional[str] = None
    timeout_seconds: Optional[int] = None
    dry_run: bool = False
    metadata: dict[str, str] = {}


class WorkerOperationRequest(ContractModel):
    """Worker operation request envelope."""

    contract_version: str = CONTRACT_VERSION
    operation: str
    requested_at: datetime
    context: WorkerContext
    payload: dict[str, Any] = {}


class WorkerWarning(ContractModel):
    """Non-fatal worker warning payload."""

    code: str
    message: str


class WorkerOperationResponse(ContractModel):
    """Worker operation response envelope."""

    contract_version: str = CONTRACT_VERSION
    operation: str
    completed_at: datetime
    state: JobState
    succeeded: bool
    correlation_id: str
    result: dict[str, Any] = {}
    warnings: list[WorkerWarning] = []
    error: Optional[ToolError] = None
