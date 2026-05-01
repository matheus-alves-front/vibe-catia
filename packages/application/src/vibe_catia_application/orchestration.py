"""Application orchestration wrapper over use case interfaces."""

from __future__ import annotations

from typing import Callable, TypeVar

from vibe_catia_domain import DomainError

from .errors import ApplicationError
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

if False:  # pragma: no cover
    from .container import ApplicationBindings

_T = TypeVar("_T")


class ApplicationOrchestrator:
    """Coordinates execution across use case interfaces with consistent errors."""

    def __init__(self, *, bindings: "ApplicationBindings") -> None:
        self._bindings = bindings

    def _run(
        self,
        *,
        use_case_name: str,
        runner: Callable[[], UseCaseOutcome[_T]],
    ) -> UseCaseOutcome[_T]:
        try:
            return runner()
        except ApplicationError as exc:
            return UseCaseOutcome(
                succeeded=False,
                summary=f"{use_case_name} failed at application layer.",
                data=None,
                error_code=exc.code,
            )
        except DomainError as exc:
            return UseCaseOutcome(
                succeeded=False,
                summary=f"{use_case_name} failed at domain layer.",
                data=None,
                error_code=getattr(exc, "code", "domain_error"),
            )
        except Exception:
            return UseCaseOutcome(
                succeeded=False,
                summary=f"{use_case_name} failed with unhandled exception.",
                data=None,
                error_code="unhandled_use_case_error",
            )

    def snapshot_environment(
        self,
        command: EnvironmentSnapshotCommand,
    ) -> UseCaseOutcome[EnvironmentSnapshotData]:
        """Run environment snapshot orchestration path."""
        return self._run(
            use_case_name="environment_snapshot",
            runner=lambda: self._bindings.environment_snapshot.execute(command),
        )

    def refresh_capabilities(
        self,
        command: CapabilityRefreshCommand,
    ) -> UseCaseOutcome[CapabilityRefreshData]:
        """Run capability refresh orchestration path."""
        return self._run(
            use_case_name="capability_refresh",
            runner=lambda: self._bindings.capability_refresh.execute(command),
        )

    def run_document_lifecycle(
        self,
        command: DocumentLifecycleCommand,
    ) -> UseCaseOutcome[DocumentLifecycleData]:
        """Run document lifecycle orchestration path."""
        return self._run(
            use_case_name="document_lifecycle",
            runner=lambda: self._bindings.document_lifecycle.execute(command),
        )

    def scan_product(self, command: ProductScanCommand) -> UseCaseOutcome[ProductScanData]:
        """Run product scan orchestration path."""
        return self._run(
            use_case_name="product_scan",
            runner=lambda: self._bindings.product_scan.execute(command),
        )

    def scan_part_health(
        self,
        command: PartHealthScanCommand,
    ) -> UseCaseOutcome[PartHealthData]:
        """Run part health scan orchestration path."""
        return self._run(
            use_case_name="part_health_scan",
            runner=lambda: self._bindings.part_health_scan.execute(command),
        )

    def execute_export(
        self,
        command: ExportExecutionCommand,
    ) -> UseCaseOutcome[ExportExecutionData]:
        """Run export orchestration path."""
        return self._run(
            use_case_name="export_execution",
            runner=lambda: self._bindings.export_execution.execute(command),
        )

    def generate_report(
        self,
        command: ReportGenerationCommand,
    ) -> UseCaseOutcome[ReportGenerationData]:
        """Run report generation orchestration path."""
        return self._run(
            use_case_name="report_generation",
            runner=lambda: self._bindings.report_generation.execute(command),
        )

    def execute_macro(
        self,
        command: MacroExecutionCommand,
    ) -> UseCaseOutcome[MacroExecutionData]:
        """Run macro execution orchestration path."""
        return self._run(
            use_case_name="macro_execution",
            runner=lambda: self._bindings.macro_execution.execute(command),
        )

    def run_approval_driven_mutation(
        self,
        command: ApprovalDrivenMutationCommand,
    ) -> UseCaseOutcome[ApprovalDrivenMutationData]:
        """Run approval-driven mutation orchestration path."""
        return self._run(
            use_case_name="approval_driven_mutation",
            runner=lambda: self._bindings.approval_driven_mutation.execute(command),
        )

    def orchestrate_job(
        self,
        command: JobOrchestrationCommand,
    ) -> UseCaseOutcome[JobOrchestrationData]:
        """Run job orchestration path."""
        return self._run(
            use_case_name="job_orchestration",
            runner=lambda: self._bindings.job_orchestration.execute(command),
        )
