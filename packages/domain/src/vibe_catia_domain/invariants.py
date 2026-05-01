"""Domain invariant validators for artifacts, jobs, and approvals."""

from __future__ import annotations

from collections.abc import Iterable
import re

from .entities import ApprovalDecision, ApprovalRequest, Artifact, Job
from .enums import ApprovalDecisionType, JobState, RiskClass
from .exceptions import (
    ApprovalInvariantError,
    ArtifactInvariantError,
    DomainInvariantError,
    InvalidJobTransitionError,
)

_SHA256_PATTERN = re.compile(r"^[0-9a-fA-F]{64}$")

_ALLOWED_JOB_TRANSITIONS: dict[JobState, set[JobState]] = {
    JobState.QUEUED: {JobState.RUNNING, JobState.CANCELLED},
    JobState.RUNNING: {
        JobState.WAITING_APPROVAL,
        JobState.COMPLETED,
        JobState.COMPLETED_WITH_WARNINGS,
        JobState.FAILED,
        JobState.CANCELLED,
        JobState.ROLLED_BACK,
    },
    JobState.WAITING_APPROVAL: {JobState.RUNNING, JobState.CANCELLED, JobState.FAILED},
    JobState.COMPLETED: set(),
    JobState.COMPLETED_WITH_WARNINGS: set(),
    JobState.FAILED: set(),
    JobState.CANCELLED: set(),
    JobState.ROLLED_BACK: set(),
}

_TERMINAL_JOB_STATES = {
    JobState.COMPLETED,
    JobState.COMPLETED_WITH_WARNINGS,
    JobState.FAILED,
    JobState.CANCELLED,
    JobState.ROLLED_BACK,
}


def _require_non_empty_strings(values: Iterable[str], *, field_name: str) -> None:
    for value in values:
        if not value.strip():
            raise ApprovalInvariantError(f"{field_name} must not contain empty strings.")


def validate_artifact_invariants(artifact: Artifact) -> None:
    """Validate artifact constraints required by the domain layer."""
    if "\n" in artifact.path or "\r" in artifact.path:
        raise ArtifactInvariantError("artifact path must not include newline characters.")
    if "/" not in artifact.media_type:
        raise ArtifactInvariantError("media_type must follow 'type/subtype' format.")
    if artifact.size_bytes is not None and artifact.size_bytes < 0:
        raise ArtifactInvariantError("size_bytes must be greater than or equal to zero.")
    if artifact.sha256 is not None and _SHA256_PATTERN.fullmatch(artifact.sha256) is None:
        raise ArtifactInvariantError("sha256 must be a 64-character hexadecimal string.")


def validate_job_transition(from_state: JobState, to_state: JobState) -> None:
    """Validate whether a job transition is allowed by canonical state machine rules."""
    if from_state == to_state:
        return
    allowed_states = _ALLOWED_JOB_TRANSITIONS[from_state]
    if to_state not in allowed_states:
        raise InvalidJobTransitionError(from_state.value, to_state.value)


def validate_job_invariants(job: Job) -> None:
    """Validate aggregate job invariants beyond constructor-level checks."""
    unique_item_ids = {item.item_id for item in job.items}
    if len(unique_item_ids) != len(job.items):
        raise DomainInvariantError("job items must have unique item_id values.")

    if job.state in _TERMINAL_JOB_STATES:
        invalid_item_states = [
            item.state
            for item in job.items
            if item.state in {JobState.QUEUED, JobState.RUNNING, JobState.WAITING_APPROVAL}
        ]
        if invalid_item_states:
            invalid_names = ", ".join(sorted(state.value for state in invalid_item_states))
            raise DomainInvariantError(
                "terminal job contains non-terminal item states: "
                f"{invalid_names}."
            )


def validate_approval_invariants(
    request: ApprovalRequest,
    decision: ApprovalDecision | None = None,
) -> None:
    """Validate approval request/decision invariants for guarded writes."""
    if request.risk_class is not RiskClass.GUARDED_WRITE:
        raise ApprovalInvariantError("approval flow is valid only for guarded_write operations.")

    if not request.proposed_actions:
        raise ApprovalInvariantError("proposed_actions must contain at least one action.")
    if not request.affected_files:
        raise ApprovalInvariantError("affected_files must contain at least one file.")
    if not request.backup_artifacts:
        raise ApprovalInvariantError("backup_artifacts must contain at least one artifact.")

    _require_non_empty_strings(request.proposed_actions, field_name="proposed_actions")
    _require_non_empty_strings(request.affected_files, field_name="affected_files")

    for backup in request.backup_artifacts:
        validate_artifact_invariants(backup)

    if decision is None:
        return

    if decision.request_id != request.request_id:
        raise ApprovalInvariantError("decision.request_id must match request.request_id.")
    if decision.correlation_id != request.correlation_id:
        raise ApprovalInvariantError("decision.correlation_id must match request.correlation_id.")
    if decision.decided_at < request.requested_at:
        raise ApprovalInvariantError("decision timestamp must be >= request timestamp.")
    if (
        decision.decision
        in {ApprovalDecisionType.REJECT, ApprovalDecisionType.REQUEST_MODIFICATION}
        and decision.reason is None
    ):
        raise ApprovalInvariantError("rejected or modification decisions require a reason.")
