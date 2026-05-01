"""Report and evidence transport models."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from .artifact import ArtifactRef
from .base import ContractModel
from .versioning import CONTRACT_VERSION


class ReportFact(ContractModel):
    """Observed fact extracted during job execution."""

    label: str
    value: str


class ReportInference(ContractModel):
    """Derived conclusion from observed report facts."""

    statement: str
    confidence: Optional[float] = None


class ReportPayload(ContractModel):
    """Structured report payload for job outcomes and evidence."""

    contract_version: str = CONTRACT_VERSION
    report_id: str
    correlation_id: str
    job_id: str
    generated_at: datetime
    worker_version: str
    capability_profile_id: str
    summary: str
    facts: list[ReportFact]
    inferences: list[ReportInference] = []
    artifacts: list[ArtifactRef] = []
    metadata: dict[str, Any] = {}
