"""Application-level test doubles for deterministic orchestration tests."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Deque, Generic, TypeVar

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

_C = TypeVar("_C")
_D = TypeVar("_D")


@dataclass
class ScriptedUseCase(Generic[_C, _D]):
    """Deterministic scripted use case implementation for unit tests."""

    script: Deque[UseCaseOutcome[_D] | Exception]
    received_commands: list[_C] = field(default_factory=list)

    def execute(self, command: _C) -> UseCaseOutcome[_D]:
        self.received_commands.append(command)
        if not self.script:
            raise RuntimeError("ScriptedUseCase has no scripted outcome.")
        next_result = self.script.popleft()
        if isinstance(next_result, Exception):
            raise next_result
        return next_result


class ScriptedEnvironmentSnapshotUseCase(
    ScriptedUseCase[EnvironmentSnapshotCommand, EnvironmentSnapshotData]
):
    """Scripted test double for environment snapshot use case."""


class ScriptedCapabilityRefreshUseCase(
    ScriptedUseCase[CapabilityRefreshCommand, CapabilityRefreshData]
):
    """Scripted test double for capability refresh use case."""


class ScriptedDocumentLifecycleUseCase(
    ScriptedUseCase[DocumentLifecycleCommand, DocumentLifecycleData]
):
    """Scripted test double for document lifecycle use case."""


class ScriptedProductScanUseCase(ScriptedUseCase[ProductScanCommand, ProductScanData]):
    """Scripted test double for product scan use case."""


class ScriptedPartHealthScanUseCase(ScriptedUseCase[PartHealthScanCommand, PartHealthData]):
    """Scripted test double for part health scan use case."""


class ScriptedExportExecutionUseCase(
    ScriptedUseCase[ExportExecutionCommand, ExportExecutionData]
):
    """Scripted test double for export execution use case."""


class ScriptedReportGenerationUseCase(
    ScriptedUseCase[ReportGenerationCommand, ReportGenerationData]
):
    """Scripted test double for report generation use case."""


class ScriptedMacroExecutionUseCase(
    ScriptedUseCase[MacroExecutionCommand, MacroExecutionData]
):
    """Scripted test double for macro execution use case."""


class ScriptedApprovalDrivenMutationUseCase(
    ScriptedUseCase[ApprovalDrivenMutationCommand, ApprovalDrivenMutationData]
):
    """Scripted test double for approval-driven mutation use case."""


class ScriptedJobOrchestrationUseCase(
    ScriptedUseCase[JobOrchestrationCommand, JobOrchestrationData]
):
    """Scripted test double for job orchestration use case."""


def outcome_success(summary: str, data: _D) -> UseCaseOutcome[_D]:
    """Build successful outcome for scripted doubles."""
    return UseCaseOutcome(succeeded=True, summary=summary, data=data)


def outcome_failure(summary: str, error_code: str) -> UseCaseOutcome[_D]:
    """Build failure outcome for scripted doubles."""
    return UseCaseOutcome(
        succeeded=False,
        summary=summary,
        data=None,
        error_code=error_code,
    )


def scripted_queue(
    *results: UseCaseOutcome[_D] | Exception,
) -> Deque[UseCaseOutcome[_D] | Exception]:
    """Build script queue for scripted use case instances."""
    return deque(results)
