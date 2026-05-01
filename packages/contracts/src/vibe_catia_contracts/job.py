"""Job orchestration transport models."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from .artifact import ArtifactRef
from .base import ContractModel
from .enums import JobState, RiskClass
from .tooling import ToolError
from .versioning import CONTRACT_VERSION


class JobItem(ContractModel):
    """Item-level execution result within a batch job."""

    contract_version: str = CONTRACT_VERSION
    item_id: str
    state: JobState
    input_ref: str
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    result: dict[str, Any] = {}
    artifacts: list[ArtifactRef] = []
    warnings: list[str] = []
    error: Optional[ToolError] = None


class Job(ContractModel):
    """Full job execution payload."""

    contract_version: str = CONTRACT_VERSION
    job_id: str
    correlation_id: str
    state: JobState
    risk_class: RiskClass
    created_at: datetime
    updated_at: datetime
    items: list[JobItem]
    metadata: dict[str, str] = {}


class JobSummary(ContractModel):
    """Aggregated summary for batch execution outcomes."""

    contract_version: str = CONTRACT_VERSION
    job_id: str
    correlation_id: str
    total_items: int
    queued_items: int
    running_items: int
    succeeded_items: int
    warning_items: int
    failed_items: int
    cancelled_items: int
    rolled_back_items: int
