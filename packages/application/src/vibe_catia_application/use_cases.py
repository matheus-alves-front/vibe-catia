"""Application use case interfaces and requirement traceability metadata."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from .models import (
    ApprovalDrivenMutationCommand,
    ApprovalDrivenMutationData,
    CapabilityRefreshCommand,
    CapabilityRefreshData,
    DocumentLifecycleCommand,
    DocumentLifecycleData,
    EnvironmentSnapshotCommand,
    EnvironmentSnapshotData,
    ExportExecutionCommand,
    ExportExecutionData,
    JobOrchestrationCommand,
    JobOrchestrationData,
    MacroExecutionCommand,
    MacroExecutionData,
    PartHealthData,
    PartHealthScanCommand,
    ProductScanCommand,
    ProductScanData,
    ReportGenerationCommand,
    ReportGenerationData,
    UseCaseOutcome,
)

USE_CASE_TRACEABILITY: dict[str, tuple[str, ...]] = {
    "environment_snapshot": ("FR-ENV-001", "FR-ENV-006"),
    "capability_refresh": ("FR-ENV-005", "FR-ENV-007"),
    "document_lifecycle": ("FR-DOC-001", "FR-DOC-003", "FR-DOC-007"),
    "product_scan": ("FR-PRD-001", "FR-PRD-003", "FR-PRD-006"),
    "part_health_scan": ("FR-PART-001", "FR-PART-005", "FR-PART-006"),
    "export_execution": ("FR-EXP-002", "FR-EXP-003", "FR-EXP-006"),
    "report_generation": ("FR-RPT-001", "FR-RPT-003", "FR-RPT-004"),
    "macro_execution": ("FR-MAC-001", "FR-MAC-002", "FR-MAC-004"),
    "approval_driven_mutation": ("FR-FIX-002", "FR-FIX-004", "FR-FIX-005", "FR-HITL-001"),
    "job_orchestration": ("FR-JOB-001", "FR-JOB-003", "FR-JOB-005"),
}

ALL_USE_CASE_KEYS: tuple[str, ...] = tuple(USE_CASE_TRACEABILITY.keys())


def traceability_for_use_case(use_case_key: str) -> tuple[str, ...]:
    """Return requirement IDs linked to a use case key."""
    return USE_CASE_TRACEABILITY[use_case_key]


@runtime_checkable
class EnvironmentSnapshotUseCase(Protocol):
    """REQ: FR-ENV-001, FR-ENV-006."""

    def execute(
        self,
        command: EnvironmentSnapshotCommand,
    ) -> UseCaseOutcome[EnvironmentSnapshotData]:
        """Execute environment snapshot workflow."""


@runtime_checkable
class CapabilityRefreshUseCase(Protocol):
    """REQ: FR-ENV-005, FR-ENV-007."""

    def execute(
        self,
        command: CapabilityRefreshCommand,
    ) -> UseCaseOutcome[CapabilityRefreshData]:
        """Execute capability refresh workflow."""


@runtime_checkable
class DocumentLifecycleUseCase(Protocol):
    """REQ: FR-DOC-001, FR-DOC-003, FR-DOC-007."""

    def execute(
        self,
        command: DocumentLifecycleCommand,
    ) -> UseCaseOutcome[DocumentLifecycleData]:
        """Execute document lifecycle operation workflow."""


@runtime_checkable
class ProductScanUseCase(Protocol):
    """REQ: FR-PRD-001, FR-PRD-003, FR-PRD-006."""

    def execute(self, command: ProductScanCommand) -> UseCaseOutcome[ProductScanData]:
        """Execute product structure scan workflow."""


@runtime_checkable
class PartHealthScanUseCase(Protocol):
    """REQ: FR-PART-001, FR-PART-005, FR-PART-006."""

    def execute(self, command: PartHealthScanCommand) -> UseCaseOutcome[PartHealthData]:
        """Execute part health scan workflow."""


@runtime_checkable
class ExportExecutionUseCase(Protocol):
    """REQ: FR-EXP-002, FR-EXP-003, FR-EXP-006."""

    def execute(
        self,
        command: ExportExecutionCommand,
    ) -> UseCaseOutcome[ExportExecutionData]:
        """Execute export workflow."""


@runtime_checkable
class ReportGenerationUseCase(Protocol):
    """REQ: FR-RPT-001, FR-RPT-003, FR-RPT-004."""

    def execute(
        self,
        command: ReportGenerationCommand,
    ) -> UseCaseOutcome[ReportGenerationData]:
        """Execute report generation workflow."""


@runtime_checkable
class MacroExecutionUseCase(Protocol):
    """REQ: FR-MAC-001, FR-MAC-002, FR-MAC-004."""

    def execute(self, command: MacroExecutionCommand) -> UseCaseOutcome[MacroExecutionData]:
        """Execute macro orchestration workflow."""


@runtime_checkable
class ApprovalDrivenMutationUseCase(Protocol):
    """REQ: FR-FIX-002, FR-FIX-004, FR-FIX-005, FR-HITL-001."""

    def execute(
        self,
        command: ApprovalDrivenMutationCommand,
    ) -> UseCaseOutcome[ApprovalDrivenMutationData]:
        """Execute approval-driven mutation workflow."""


@runtime_checkable
class JobOrchestrationUseCase(Protocol):
    """REQ: FR-JOB-001, FR-JOB-003, FR-JOB-005."""

    def execute(
        self,
        command: JobOrchestrationCommand,
    ) -> UseCaseOutcome[JobOrchestrationData]:
        """Execute job orchestration workflow."""
