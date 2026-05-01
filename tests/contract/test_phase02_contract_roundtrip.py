"""Contract package round-trip and schema tests for Phase 02."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS_SRC = ROOT / "packages" / "contracts" / "src"

if str(CONTRACTS_SRC) not in sys.path:
    sys.path.insert(0, str(CONTRACTS_SRC))

from vibe_catia_contracts import (  # noqa: E402
    ApprovalDecision,
    ApprovalDecisionType,
    ApprovalRequest,
    ArtifactClass,
    ArtifactRef,
    CapabilityAvailability,
    CapabilityProfile,
    CONTRACT_VERSION,
    ErrorDomain,
    Job,
    JobItem,
    JobState,
    JobSummary,
    ReplayFixture,
    ReportFact,
    ReportInference,
    ReportPayload,
    RiskClass,
    SourceLayer,
    ToolDomain,
    ToolError,
    ToolRequest,
    ToolResponse,
    WorkerContext,
    WorkerOperationRequest,
    WorkerOperationResponse,
    WorkerWarning,
    attach_contract_version,
    export_schema_bundle,
)


class Phase02ContractRoundTripTests(unittest.TestCase):
    def _now(self) -> datetime:
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _artifact(self, correlation_id: str) -> ArtifactRef:
        return ArtifactRef(
            artifact_id="art-1",
            artifact_class=ArtifactClass.STRUCTURED_RESULT,
            path="artifacts/job-1/result.json",
            media_type="application/json",
            created_at=self._now(),
            correlation_id=correlation_id,
            size_bytes=123,
        )

    def test_capability_profile_round_trip(self) -> None:
        availability = CapabilityAvailability(
            supported_by_product=True,
            available_on_host=True,
            usable_in_session=False,
            reason="license_missing",
        )
        profile = CapabilityProfile(
            profile_id="cap-001",
            catia_release="V5R24",
            worker_version="0.1.0",
            discovered_at=self._now(),
            workbenches={"part_design": availability},
            export_formats={"step": availability},
            macros={"mass_props": availability},
            plugin_capabilities={"catia_part": availability},
            policy_restrictions=["guarded_write_only"],
        )

        dumped = profile.model_dump()
        loaded = CapabilityProfile.model_validate(dumped)

        self.assertEqual(loaded.contract_version, CONTRACT_VERSION)
        self.assertEqual(loaded.workbenches["part_design"].usable_in_session, False)
        self.assertEqual(loaded.policy_restrictions, ["guarded_write_only"])

    def test_worker_request_response_round_trip(self) -> None:
        context = WorkerContext(
            correlation_id="corr-123",
            requested_by="agent",
            dry_run=True,
            metadata={"origin": "tests"},
        )
        request = WorkerOperationRequest(
            operation="document.inspect",
            requested_at=self._now(),
            context=context,
            payload={"path": "sample.CATPart"},
        )

        dumped_req = request.model_dump()
        loaded_req = WorkerOperationRequest.model_validate(dumped_req)

        self.assertEqual(loaded_req.context.correlation_id, "corr-123")
        self.assertEqual(loaded_req.payload["path"], "sample.CATPart")

        error = ToolError(
            code="CATIA_SESSION_UNAVAILABLE",
            message="Session not available",
            domain=ErrorDomain.WORKER,
            retryable=True,
            source_layer=SourceLayer.WORKER,
            correlation_id="corr-123",
            details={"attempt": 1},
        )

        response = WorkerOperationResponse(
            operation="document.inspect",
            completed_at=self._now(),
            state=JobState.FAILED,
            succeeded=False,
            correlation_id="corr-123",
            warnings=[WorkerWarning(code="WARN1", message="first warning")],
            error=error,
        )

        dumped_resp = response.model_dump()
        loaded_resp = WorkerOperationResponse.model_validate(dumped_resp)

        self.assertFalse(loaded_resp.succeeded)
        self.assertEqual(loaded_resp.state, JobState.FAILED)
        self.assertEqual(loaded_resp.error.domain, ErrorDomain.WORKER)

    def test_tool_envelopes_and_artifacts_round_trip(self) -> None:
        request = ToolRequest(
            tool_name="environment.snapshot",
            tool_version="1.0.0",
            tool_domain=ToolDomain.ENVIRONMENT,
            risk_class=RiskClass.READ_ONLY,
            correlation_id="corr-xyz",
            requested_at=self._now(),
            dry_run=False,
            capability_dependencies=["environment.available"],
            payload={"scope": "full"},
        )

        response = ToolResponse(
            tool_name=request.tool_name,
            tool_version=request.tool_version,
            correlation_id=request.correlation_id,
            succeeded=True,
            completed_at=self._now(),
            result={"ok": True},
            artifacts=[self._artifact(request.correlation_id)],
        )

        dumped = response.model_dump()
        loaded = ToolResponse.model_validate(dumped)

        self.assertTrue(loaded.succeeded)
        self.assertEqual(loaded.artifacts[0].artifact_class, ArtifactClass.STRUCTURED_RESULT)
        self.assertEqual(loaded.result["ok"], True)

    def test_job_models_round_trip(self) -> None:
        correlation_id = "corr-job"
        item = JobItem(
            item_id="item-1",
            state=JobState.COMPLETED,
            input_ref="inputs/a.CATPart",
            started_at=self._now(),
            completed_at=self._now(),
            result={"updated": True},
            artifacts=[self._artifact(correlation_id)],
            warnings=["minor warning"],
        )
        job = Job(
            job_id="job-1",
            correlation_id=correlation_id,
            state=JobState.COMPLETED_WITH_WARNINGS,
            risk_class=RiskClass.SAFE_WRITE,
            created_at=self._now(),
            updated_at=self._now(),
            items=[item],
            metadata={"batch": "A"},
        )
        summary = JobSummary(
            job_id=job.job_id,
            correlation_id=correlation_id,
            total_items=1,
            queued_items=0,
            running_items=0,
            succeeded_items=1,
            warning_items=1,
            failed_items=0,
            cancelled_items=0,
            rolled_back_items=0,
        )

        loaded_job = Job.model_validate(job.model_dump())
        loaded_summary = JobSummary.model_validate(summary.model_dump())

        self.assertEqual(loaded_job.items[0].item_id, "item-1")
        self.assertEqual(loaded_job.state, JobState.COMPLETED_WITH_WARNINGS)
        self.assertEqual(loaded_summary.warning_items, 1)

    def test_approval_models_round_trip(self) -> None:
        correlation_id = "corr-approval"
        approval_request = ApprovalRequest(
            request_id="apr-1",
            correlation_id=correlation_id,
            requested_at=self._now(),
            requested_by="operator",
            risk_class=RiskClass.GUARDED_WRITE,
            proposed_actions=["Update parameters", "Save document"],
            affected_files=["A.CATPart"],
            backup_artifacts=[self._artifact(correlation_id)],
            notes="Requires lead approval",
        )
        decision = ApprovalDecision(
            request_id=approval_request.request_id,
            correlation_id=correlation_id,
            decided_at=self._now(),
            decided_by="lead.engineer",
            decision=ApprovalDecisionType.APPROVE,
            reason="Validated by checklist",
        )

        loaded_request = ApprovalRequest.model_validate(approval_request.model_dump())
        loaded_decision = ApprovalDecision.model_validate(decision.model_dump())

        self.assertEqual(loaded_request.risk_class, RiskClass.GUARDED_WRITE)
        self.assertEqual(loaded_decision.decision, ApprovalDecisionType.APPROVE)

    def test_replay_fixture_round_trip(self) -> None:
        fixture = ReplayFixture(
            fixture_id="fix-1",
            scenario_id="missing-component",
            source_catia_release="V5R24",
            capability_profile_id="cap-1",
            operation="product.scan",
            recorded_at=self._now(),
            request_payload={"path": "prod.CATProduct"},
            response_payload={"broken_links": 1},
            artifacts=[self._artifact("corr-replay")],
        )

        loaded = ReplayFixture.model_validate(fixture.model_dump())
        self.assertEqual(loaded.scenario_id, "missing-component")
        self.assertEqual(loaded.response_payload["broken_links"], 1)

    def test_report_payload_round_trip(self) -> None:
        report = ReportPayload(
            report_id="rpt-1",
            correlation_id="corr-report",
            job_id="job-2",
            generated_at=self._now(),
            worker_version="0.1.0",
            capability_profile_id="cap-1",
            summary="Inspection completed with one warning",
            facts=[ReportFact(label="broken_links", value="1")],
            inferences=[ReportInference(statement="Repair recommended", confidence=0.91)],
            artifacts=[self._artifact("corr-report")],
            metadata={"format": "markdown"},
        )

        loaded = ReportPayload.model_validate(report.model_dump())
        self.assertEqual(loaded.facts[0].label, "broken_links")
        self.assertEqual(loaded.inferences[0].statement, "Repair recommended")

    def test_schema_export_bundle(self) -> None:
        bundle = export_schema_bundle(
            [
                CapabilityProfile,
                WorkerOperationRequest,
                WorkerOperationResponse,
                ToolRequest,
                ToolResponse,
                Job,
                ApprovalRequest,
                ReplayFixture,
                ReportPayload,
            ]
        )

        self.assertIn("CapabilityProfile", bundle)
        self.assertIn("properties", bundle["CapabilityProfile"])
        self.assertIn("contract_version", bundle["ToolRequest"]["properties"])
        self.assertIn("request_payload", bundle["ReplayFixture"]["properties"])

    def test_version_attachment_helper(self) -> None:
        payload = {"tool_name": "x"}
        with_version = attach_contract_version(payload)

        self.assertEqual(with_version["contract_version"], CONTRACT_VERSION)
        self.assertEqual(with_version["tool_name"], "x")


if __name__ == "__main__":
    unittest.main()
