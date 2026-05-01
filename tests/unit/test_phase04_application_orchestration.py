"""Application-layer wiring and orchestration tests."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
APPLICATION_SRC = ROOT / "packages" / "application" / "src"
DOMAIN_SRC = ROOT / "packages" / "domain" / "src"
if str(APPLICATION_SRC) not in sys.path:
    sys.path.insert(0, str(APPLICATION_SRC))
if str(DOMAIN_SRC) not in sys.path:
    sys.path.insert(0, str(DOMAIN_SRC))

from vibe_catia_application import (  # noqa: E402
    ALL_USE_CASE_KEYS,
    ApplicationServiceContainer,
    CapabilityRefreshData,
    DocumentAction,
    DocumentLifecycleData,
    EnvironmentSnapshotCommand,
    EnvironmentSnapshotData,
    ExecutionContext,
    ExportExecutionData,
    JobOrchestrationData,
    MacroExecutionData,
    PartHealthData,
    ProductScanData,
    ReportGenerationData,
    ScriptedApprovalDrivenMutationUseCase,
    ScriptedCapabilityRefreshUseCase,
    ScriptedDocumentLifecycleUseCase,
    ScriptedEnvironmentSnapshotUseCase,
    ScriptedExportExecutionUseCase,
    ScriptedJobOrchestrationUseCase,
    ScriptedMacroExecutionUseCase,
    ScriptedPartHealthScanUseCase,
    ScriptedProductScanUseCase,
    ScriptedReportGenerationUseCase,
    USE_CASE_TRACEABILITY,
    UseCaseNotRegisteredError,
    scripted_queue,
)
from vibe_catia_application.models import ApprovalDrivenMutationData, UseCaseOutcome  # noqa: E402
from vibe_catia_domain import (  # noqa: E402
    ApprovalRequest,
    Artifact,
    ArtifactClass,
    CapabilityAvailability,
    CapabilityProfile,
    JobState,
    RiskClass,
)


def _make_capability_profile() -> CapabilityProfile:
    now = datetime.now(tz=timezone.utc)
    availability = CapabilityAvailability(
        supported_by_product=True,
        available_on_host=True,
        usable_in_session=True,
    )
    return CapabilityProfile(
        profile_id="profile-001",
        catia_release="V5R24",
        worker_version="0.1.0",
        discovered_at=now,
        workbenches={"part_design": availability},
        export_formats={"step": availability},
        macros={"macro_x": availability},
        plugin_capabilities={"catia_part": availability},
    )


def _make_backup_artifact() -> Artifact:
    return Artifact(
        artifact_id="artifact-001",
        artifact_class=ArtifactClass.BACKUP,
        path="artifacts/job-1/backups/source.CATPart",
        media_type="application/octet-stream",
        created_at=datetime.now(tz=timezone.utc),
        correlation_id="corr-001",
        sha256="a" * 64,
    )


def _make_container(
    env_script: tuple[UseCaseOutcome[EnvironmentSnapshotData] | Exception, ...],
) -> ApplicationServiceContainer:
    profile = _make_capability_profile()
    backup = _make_backup_artifact()

    container = ApplicationServiceContainer()
    container.register(
        "environment_snapshot",
        ScriptedEnvironmentSnapshotUseCase(scripted_queue(*env_script)),
    )
    container.register(
        "capability_refresh",
        ScriptedCapabilityRefreshUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="refreshed",
                    data=CapabilityRefreshData(
                        capability_profile=profile,
                        changed_capabilities=("part_design",),
                    ),
                )
            )
        ),
    )
    container.register(
        "document_lifecycle",
        ScriptedDocumentLifecycleUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="opened",
                    data=DocumentLifecycleData(
                        action=DocumentAction.OPEN,
                        document_path="models/a.CATPart",
                        backup_artifact=backup,
                        changed=False,
                    ),
                )
            )
        ),
    )
    container.register(
        "product_scan",
        ScriptedProductScanUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="product scanned",
                    data=ProductScanData(
                        root_document_path="assembly.CATProduct",
                        node_count=5,
                        broken_links=(),
                    ),
                )
            )
        ),
    )
    container.register(
        "part_health_scan",
        ScriptedPartHealthScanUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="part healthy",
                    data=PartHealthData(
                        part_document_path="part.CATPart",
                        healthy=True,
                        issues=(),
                    ),
                )
            )
        ),
    )
    container.register(
        "export_execution",
        ScriptedExportExecutionUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="exported",
                    data=ExportExecutionData(
                        source_document_path="part.CATPart",
                        output_path="exports/part.step",
                        export_format="step",
                        artifact=backup,
                    ),
                )
            )
        ),
    )
    container.register(
        "report_generation",
        ScriptedReportGenerationUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="report generated",
                    data=ReportGenerationData(
                        job_id="job-001",
                        output_format="markdown",
                        artifact=backup,
                    ),
                )
            )
        ),
    )
    container.register(
        "macro_execution",
        ScriptedMacroExecutionUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="macro executed",
                    data=MacroExecutionData(
                        macro_id="macro.x",
                        return_code=0,
                        outputs={"status": "ok"},
                    ),
                )
            )
        ),
    )
    container.register(
        "approval_driven_mutation",
        ScriptedApprovalDrivenMutationUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="approval applied",
                    data=ApprovalDrivenMutationData(
                        request_id="approval-001",
                        approved=True,
                        applied=True,
                    ),
                )
            )
        ),
    )
    container.register(
        "job_orchestration",
        ScriptedJobOrchestrationUseCase(
            scripted_queue(
                UseCaseOutcome(
                    succeeded=True,
                    summary="job completed",
                    data=JobOrchestrationData(
                        job_id="job-001",
                        state=JobState.COMPLETED,
                        processed_items=1,
                        failed_items=0,
                    ),
                )
            )
        ),
    )
    return container


class ApplicationOrchestrationTests(unittest.TestCase):
    def test_traceability_mapping_covers_all_use_cases(self) -> None:
        self.assertEqual(set(ALL_USE_CASE_KEYS), set(USE_CASE_TRACEABILITY.keys()))
        for key, req_ids in USE_CASE_TRACEABILITY.items():
            self.assertTrue(req_ids, key)
            for req_id in req_ids:
                self.assertTrue(req_id.startswith("FR-"), f"{key}: {req_id}")

    def test_container_requires_all_bindings(self) -> None:
        container = ApplicationServiceContainer()
        with self.assertRaises(UseCaseNotRegisteredError) as ctx:
            container.build_orchestrator()
        self.assertIn("environment_snapshot", ctx.exception.missing_use_cases)

    def test_orchestrator_success_branch_environment_snapshot(self) -> None:
        profile = _make_capability_profile()
        container = _make_container(
            (
                UseCaseOutcome(
                    succeeded=True,
                    summary="snapshot collected",
                    data=EnvironmentSnapshotData(
                        runtime_mode="mock",
                        observed_at=datetime.now(tz=timezone.utc),
                        capability_profile=profile,
                    ),
                ),
            ),
        )
        orchestrator = container.build_orchestrator()
        result = orchestrator.snapshot_environment(
            EnvironmentSnapshotCommand(
                context=ExecutionContext(
                    correlation_id="corr-001",
                    requested_by="tester",
                ),
                include_capabilities=True,
            )
        )
        self.assertTrue(result.succeeded)
        self.assertIsNotNone(result.data)
        assert result.data is not None
        self.assertEqual(result.data.runtime_mode, "mock")

    def test_orchestrator_failure_branch_from_exception(self) -> None:
        container = _make_container((RuntimeError("boom"),))
        orchestrator = container.build_orchestrator()
        result = orchestrator.snapshot_environment(
            EnvironmentSnapshotCommand(
                context=ExecutionContext(
                    correlation_id="corr-002",
                    requested_by="tester",
                ),
                include_capabilities=True,
            )
        )
        self.assertFalse(result.succeeded)
        self.assertEqual(result.error_code, "unhandled_use_case_error")

    def test_orchestrator_preserves_explicit_failure_outcome(self) -> None:
        container = _make_container(
            (
                UseCaseOutcome[EnvironmentSnapshotData](
                    succeeded=False,
                    summary="worker rejected snapshot",
                    data=None,
                    error_code="worker_rejected",
                ),
            ),
        )
        orchestrator = container.build_orchestrator()
        result = orchestrator.snapshot_environment(
            EnvironmentSnapshotCommand(
                context=ExecutionContext(
                    correlation_id="corr-003",
                    requested_by="tester",
                ),
                include_capabilities=False,
            )
        )
        self.assertFalse(result.succeeded)
        self.assertEqual(result.error_code, "worker_rejected")

    def test_approval_request_model_works_with_application_commands(self) -> None:
        backup = _make_backup_artifact()
        request = ApprovalRequest(
            request_id="approval-001",
            correlation_id="corr-approval-1",
            requested_at=datetime.now(tz=timezone.utc),
            requested_by="engineer",
            risk_class=RiskClass.GUARDED_WRITE,
            proposed_actions=("fix metadata",),
            affected_files=("part.CATPart",),
            backup_artifacts=(backup,),
        )
        self.assertEqual(request.request_id, "approval-001")


if __name__ == "__main__":
    unittest.main()
