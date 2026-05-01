"""Typed command and result models for application use cases."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Generic, Mapping, TypeVar

from vibe_catia_domain import (
    ApprovalDecision,
    ApprovalRequest,
    Artifact,
    CapabilityProfile,
    JobState,
)

from .errors import ApplicationError

_T = TypeVar("_T")


def _require_non_empty(value: str, field_name: str) -> str:
    candidate = value.strip()
    if not candidate:
        raise ApplicationError(f"{field_name} must not be empty.", code="invalid_command")
    return candidate


@dataclass(frozen=True, slots=True)
class ExecutionContext:
    """Execution metadata shared by every application use case command."""

    correlation_id: str
    requested_by: str
    dry_run: bool = False
    requested_at: datetime = field(default_factory=lambda: datetime.now(tz=timezone.utc))
    metadata: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "correlation_id",
            _require_non_empty(self.correlation_id, "correlation_id"),
        )
        object.__setattr__(
            self,
            "requested_by",
            _require_non_empty(self.requested_by, "requested_by"),
        )
        if self.requested_at.tzinfo is None:
            raise ApplicationError("requested_at must be timezone-aware.", code="invalid_command")


@dataclass(frozen=True, slots=True)
class UseCaseOutcome(Generic[_T]):
    """Standardized use case execution outcome envelope."""

    succeeded: bool
    summary: str
    data: _T | None = None
    error_code: str | None = None
    warnings: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.summary.strip():
            raise ApplicationError("summary must not be empty.", code="invalid_outcome")
        if self.succeeded and self.error_code is not None:
            raise ApplicationError(
                "succeeded outcome must not include error_code.",
                code="invalid_outcome",
            )
        if not self.succeeded and self.error_code is None:
            raise ApplicationError(
                "failed outcome must include error_code.",
                code="invalid_outcome",
            )


class DocumentAction(str, Enum):
    """Supported document lifecycle operations for Phase 04 scope."""

    OPEN = "open"
    SAVE = "save"
    BACKUP = "backup"
    CLOSE = "close"


@dataclass(frozen=True, slots=True)
class JobPlanItem:
    """One item in an application-level orchestration plan."""

    item_id: str
    operation: str
    input_ref: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "item_id", _require_non_empty(self.item_id, "item_id"))
        object.__setattr__(self, "operation", _require_non_empty(self.operation, "operation"))
        object.__setattr__(self, "input_ref", _require_non_empty(self.input_ref, "input_ref"))


@dataclass(frozen=True, slots=True)
class EnvironmentSnapshotCommand:
    """Command for environment snapshot use case."""

    context: ExecutionContext
    include_capabilities: bool = True


@dataclass(frozen=True, slots=True)
class CapabilityRefreshCommand:
    """Command for capability refresh use case."""

    context: ExecutionContext
    force_refresh: bool = False


@dataclass(frozen=True, slots=True)
class DocumentLifecycleCommand:
    """Command for document open/save/backup/close flows."""

    context: ExecutionContext
    action: DocumentAction
    document_path: str
    backup_target_path: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "document_path",
            _require_non_empty(self.document_path, "document_path"),
        )


@dataclass(frozen=True, slots=True)
class ProductScanCommand:
    """Command for product structure scan."""

    context: ExecutionContext
    root_document_path: str
    max_depth: int | None = None
    include_broken_links: bool = True

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "root_document_path",
            _require_non_empty(self.root_document_path, "root_document_path"),
        )


@dataclass(frozen=True, slots=True)
class PartHealthScanCommand:
    """Command for part health scan."""

    context: ExecutionContext
    part_document_path: str

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "part_document_path",
            _require_non_empty(self.part_document_path, "part_document_path"),
        )


@dataclass(frozen=True, slots=True)
class ExportExecutionCommand:
    """Command for export execution."""

    context: ExecutionContext
    source_document_path: str
    export_format: str
    output_path: str
    overwrite: bool = False

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "source_document_path",
            _require_non_empty(self.source_document_path, "source_document_path"),
        )
        object.__setattr__(
            self,
            "export_format",
            _require_non_empty(self.export_format, "export_format"),
        )
        object.__setattr__(
            self,
            "output_path",
            _require_non_empty(self.output_path, "output_path"),
        )


@dataclass(frozen=True, slots=True)
class ReportGenerationCommand:
    """Command for structured report generation."""

    context: ExecutionContext
    job_id: str
    output_format: str = "markdown"

    def __post_init__(self) -> None:
        object.__setattr__(self, "job_id", _require_non_empty(self.job_id, "job_id"))
        object.__setattr__(
            self,
            "output_format",
            _require_non_empty(self.output_format, "output_format"),
        )


@dataclass(frozen=True, slots=True)
class MacroExecutionCommand:
    """Command for macro execution orchestration."""

    context: ExecutionContext
    macro_id: str
    arguments: Mapping[str, str | int | float | bool | None] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "macro_id", _require_non_empty(self.macro_id, "macro_id"))


@dataclass(frozen=True, slots=True)
class ApprovalDrivenMutationCommand:
    """Command for approval-driven mutation flow orchestration."""

    context: ExecutionContext
    approval_request: ApprovalRequest
    approval_decision: ApprovalDecision | None = None
    execute_on_approval: bool = False


@dataclass(frozen=True, slots=True)
class JobOrchestrationCommand:
    """Command for job orchestration flows."""

    context: ExecutionContext
    job_id: str
    plan_items: tuple[JobPlanItem, ...]
    resume: bool = False

    def __post_init__(self) -> None:
        object.__setattr__(self, "job_id", _require_non_empty(self.job_id, "job_id"))
        if not self.plan_items:
            raise ApplicationError(
                "plan_items must contain at least one item.",
                code="invalid_command",
            )


@dataclass(frozen=True, slots=True)
class EnvironmentSnapshotData:
    """Result payload for environment snapshot."""

    runtime_mode: str
    observed_at: datetime
    capability_profile: CapabilityProfile | None


@dataclass(frozen=True, slots=True)
class CapabilityRefreshData:
    """Result payload for capability refresh."""

    capability_profile: CapabilityProfile
    changed_capabilities: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class DocumentLifecycleData:
    """Result payload for document lifecycle operations."""

    action: DocumentAction
    document_path: str
    backup_artifact: Artifact | None
    changed: bool


@dataclass(frozen=True, slots=True)
class ProductScanData:
    """Result payload for product scan."""

    root_document_path: str
    node_count: int
    broken_links: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PartHealthData:
    """Result payload for part health scan."""

    part_document_path: str
    healthy: bool
    issues: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ExportExecutionData:
    """Result payload for export execution."""

    source_document_path: str
    output_path: str
    export_format: str
    artifact: Artifact | None


@dataclass(frozen=True, slots=True)
class ReportGenerationData:
    """Result payload for report generation."""

    job_id: str
    output_format: str
    artifact: Artifact | None


@dataclass(frozen=True, slots=True)
class MacroExecutionData:
    """Result payload for macro execution."""

    macro_id: str
    return_code: int
    outputs: Mapping[str, str]


@dataclass(frozen=True, slots=True)
class ApprovalDrivenMutationData:
    """Result payload for approval-driven mutation flow."""

    request_id: str
    approved: bool
    applied: bool


@dataclass(frozen=True, slots=True)
class JobOrchestrationData:
    """Result payload for job orchestration."""

    job_id: str
    state: JobState
    processed_items: int
    failed_items: int
