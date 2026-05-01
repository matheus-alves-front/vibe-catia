"""Application service container for use case wiring."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, cast

from .errors import UseCaseNotRegisteredError
from .orchestration import ApplicationOrchestrator
from .use_cases import (
    ALL_USE_CASE_KEYS,
    ApprovalDrivenMutationUseCase,
    CapabilityRefreshUseCase,
    DocumentLifecycleUseCase,
    EnvironmentSnapshotUseCase,
    ExportExecutionUseCase,
    JobOrchestrationUseCase,
    MacroExecutionUseCase,
    PartHealthScanUseCase,
    ProductScanUseCase,
    ReportGenerationUseCase,
)

_USE_CASE_PROTOCOLS = {
    "environment_snapshot": EnvironmentSnapshotUseCase,
    "capability_refresh": CapabilityRefreshUseCase,
    "document_lifecycle": DocumentLifecycleUseCase,
    "product_scan": ProductScanUseCase,
    "part_health_scan": PartHealthScanUseCase,
    "export_execution": ExportExecutionUseCase,
    "report_generation": ReportGenerationUseCase,
    "macro_execution": MacroExecutionUseCase,
    "approval_driven_mutation": ApprovalDrivenMutationUseCase,
    "job_orchestration": JobOrchestrationUseCase,
}


@dataclass(frozen=True, slots=True)
class ApplicationBindings:
    """Typed bindings for application use case interfaces."""

    environment_snapshot: EnvironmentSnapshotUseCase
    capability_refresh: CapabilityRefreshUseCase
    document_lifecycle: DocumentLifecycleUseCase
    product_scan: ProductScanUseCase
    part_health_scan: PartHealthScanUseCase
    export_execution: ExportExecutionUseCase
    report_generation: ReportGenerationUseCase
    macro_execution: MacroExecutionUseCase
    approval_driven_mutation: ApprovalDrivenMutationUseCase
    job_orchestration: JobOrchestrationUseCase


class ApplicationServiceContainer:
    """Small explicit DI container for use case registration and validation."""

    def __init__(self) -> None:
        self._bindings: dict[str, Any] = {}

    def register(self, use_case_key: str, use_case_impl: Any) -> None:
        """Register one use case implementation by canonical key."""
        if use_case_key not in _USE_CASE_PROTOCOLS:
            raise KeyError(f"Unknown use case key: {use_case_key}")
        protocol_cls = _USE_CASE_PROTOCOLS[use_case_key]
        if not isinstance(use_case_impl, protocol_cls):
            raise TypeError(
                "Implementation for "
                f"{use_case_key} does not satisfy protocol "
                f"{protocol_cls.__name__}."
            )
        self._bindings[use_case_key] = use_case_impl

    def missing_bindings(self) -> tuple[str, ...]:
        """Return missing required use case keys."""
        return tuple(key for key in ALL_USE_CASE_KEYS if key not in self._bindings)

    def build_bindings(self) -> ApplicationBindings:
        """Return typed immutable binding set after full wiring validation."""
        missing = self.missing_bindings()
        if missing:
            raise UseCaseNotRegisteredError(missing)

        return ApplicationBindings(
            environment_snapshot=cast(
                EnvironmentSnapshotUseCase,
                self._bindings["environment_snapshot"],
            ),
            capability_refresh=cast(CapabilityRefreshUseCase, self._bindings["capability_refresh"]),
            document_lifecycle=cast(DocumentLifecycleUseCase, self._bindings["document_lifecycle"]),
            product_scan=cast(ProductScanUseCase, self._bindings["product_scan"]),
            part_health_scan=cast(PartHealthScanUseCase, self._bindings["part_health_scan"]),
            export_execution=cast(ExportExecutionUseCase, self._bindings["export_execution"]),
            report_generation=cast(ReportGenerationUseCase, self._bindings["report_generation"]),
            macro_execution=cast(MacroExecutionUseCase, self._bindings["macro_execution"]),
            approval_driven_mutation=cast(
                ApprovalDrivenMutationUseCase,
                self._bindings["approval_driven_mutation"],
            ),
            job_orchestration=cast(JobOrchestrationUseCase, self._bindings["job_orchestration"]),
        )

    def build_orchestrator(self) -> ApplicationOrchestrator:
        """Build orchestrator over validated use case bindings."""
        return ApplicationOrchestrator(bindings=self.build_bindings())
