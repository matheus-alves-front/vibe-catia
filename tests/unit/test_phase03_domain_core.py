"""Pure-domain tests for entities, invariants, normalization, and classification."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
DOMAIN_SRC = ROOT / "packages" / "domain" / "src"
if str(DOMAIN_SRC) not in sys.path:
    sys.path.insert(0, str(DOMAIN_SRC))

from vibe_catia_domain import (  # noqa: E402
    ApprovalDecision,
    ApprovalDecisionType,
    ApprovalRequest,
    Artifact,
    ArtifactClass,
    CapabilityAvailability,
    DomainInvariantError,
    Job,
    JobItem,
    JobState,
    ResultClassification,
    RiskClass,
    classify_capability_execution_result,
    normalize_capability_profile,
    validate_approval_invariants,
    validate_artifact_invariants,
    validate_job_invariants,
    validate_job_transition,
)


class DomainCoreTests(unittest.TestCase):
    def test_artifact_invariants_reject_invalid_sha256(self) -> None:
        artifact = Artifact(
            artifact_id="artifact-001",
            artifact_class=ArtifactClass.BACKUP,
            path="artifacts/job-1/backup/file.CATPart",
            media_type="application/octet-stream",
            created_at=datetime.now(tz=timezone.utc),
            correlation_id="corr-001",
            size_bytes=1,
            sha256="not-a-hash",
        )
        with self.assertRaises(DomainInvariantError):
            validate_artifact_invariants(artifact)

    def test_job_transition_allows_queue_to_running(self) -> None:
        validate_job_transition(JobState.QUEUED, JobState.RUNNING)

    def test_job_transition_rejects_completed_to_running(self) -> None:
        with self.assertRaises(DomainInvariantError):
            validate_job_transition(JobState.COMPLETED, JobState.RUNNING)

    def test_job_invariants_reject_terminal_job_with_running_item(self) -> None:
        now = datetime.now(tz=timezone.utc)
        job = Job(
            job_id="job-001",
            correlation_id="corr-job-001",
            state=JobState.COMPLETED,
            risk_class=RiskClass.READ_ONLY,
            created_at=now - timedelta(minutes=2),
            updated_at=now,
            items=(
                JobItem(item_id="item-001", state=JobState.RUNNING, input_ref="input://a"),
            ),
        )
        with self.assertRaises(DomainInvariantError):
            validate_job_invariants(job)

    def test_approval_invariants_require_guarded_write(self) -> None:
        now = datetime.now(tz=timezone.utc)
        backup = Artifact(
            artifact_id="artifact-100",
            artifact_class=ArtifactClass.BACKUP,
            path="artifacts/job-1/backups/source.CATPart",
            media_type="application/octet-stream",
            created_at=now,
            correlation_id="corr-approval-1",
            sha256="a" * 64,
        )
        request = ApprovalRequest(
            request_id="approval-001",
            correlation_id="corr-approval-1",
            requested_at=now,
            requested_by="engineer",
            risk_class=RiskClass.SAFE_WRITE,
            proposed_actions=("update parameters",),
            affected_files=("source.CATPart",),
            backup_artifacts=(backup,),
        )

        with self.assertRaises(DomainInvariantError):
            validate_approval_invariants(request)

    def test_approval_invariants_with_decision(self) -> None:
        now = datetime.now(tz=timezone.utc)
        backup = Artifact(
            artifact_id="artifact-101",
            artifact_class=ArtifactClass.BACKUP,
            path="artifacts/job-1/backups/source.CATPart",
            media_type="application/octet-stream",
            created_at=now,
            correlation_id="corr-approval-2",
            sha256="b" * 64,
        )
        request = ApprovalRequest(
            request_id="approval-002",
            correlation_id="corr-approval-2",
            requested_at=now,
            requested_by="engineer",
            risk_class=RiskClass.GUARDED_WRITE,
            proposed_actions=("rebuild product tree",),
            affected_files=("assembly.CATProduct",),
            backup_artifacts=(backup,),
        )
        decision = ApprovalDecision(
            request_id="approval-002",
            correlation_id="corr-approval-2",
            decided_at=now + timedelta(minutes=1),
            decided_by="lead",
            decision=ApprovalDecisionType.APPROVE,
        )

        validate_approval_invariants(request, decision)

    def test_capability_profile_normalization(self) -> None:
        profile = normalize_capability_profile(
            {
                "profile_id": "profile-001",
                "catia_release": "V5R24",
                "worker_version": "0.1.0",
                "discovered_at": "2026-03-05T00:00:00+00:00",
                "workbenches": {
                    "Part Design": {
                        "supported_by_product": True,
                        "available_on_host": "yes",
                        "usable_in_session": True,
                        "reason": "available",
                    }
                },
                "export_formats": {},
                "macros": {},
                "plugin_capabilities": {},
            }
        )
        self.assertIn("part_design", profile.workbenches)
        self.assertEqual(profile.catia_release, "V5R24")

    def test_result_classification_helpers(self) -> None:
        capability = CapabilityAvailability(
            supported_by_product=True,
            available_on_host=True,
            usable_in_session=True,
        )
        self.assertEqual(
            classify_capability_execution_result(
                capability,
                applicable=True,
                succeeded=True,
            ),
            ResultClassification.SUCCESS,
        )

        unsupported = CapabilityAvailability(
            supported_by_product=False,
            available_on_host=False,
            usable_in_session=False,
            reason="missing license",
        )
        self.assertEqual(
            classify_capability_execution_result(
                unsupported,
                applicable=True,
                succeeded=False,
            ),
            ResultClassification.UNSUPPORTED,
        )
        self.assertEqual(
            classify_capability_execution_result(
                capability,
                applicable=False,
                succeeded=False,
            ),
            ResultClassification.NOT_APPLICABLE,
        )


if __name__ == "__main__":
    unittest.main()
