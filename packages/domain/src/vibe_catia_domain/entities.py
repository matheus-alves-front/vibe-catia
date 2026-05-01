"""Core domain entities mirroring canonical contract concepts."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from .enums import ApprovalDecisionType, ArtifactClass, JobState, RiskClass
from .exceptions import DomainInvariantError
from .value_objects import CorrelationId, EntityId


def _ensure_non_empty(value: str, field_name: str) -> str:
    candidate = value.strip()
    if not candidate:
        raise DomainInvariantError(f"{field_name} must not be empty.")
    return candidate


@dataclass(slots=True, frozen=True)
class CapabilityAvailability:
    """Availability status for a single capability dimension."""

    supported_by_product: bool
    available_on_host: bool
    usable_in_session: bool
    reason: str | None = None

    def __post_init__(self) -> None:
        if self.reason is not None and not self.reason.strip():
            raise DomainInvariantError("reason must be None or a non-empty string.")


@dataclass(slots=True, frozen=True)
class CapabilityProfile:
    """Normalized capability snapshot for an active runtime."""

    profile_id: str
    catia_release: str
    worker_version: str
    discovered_at: datetime
    workbenches: dict[str, CapabilityAvailability]
    export_formats: dict[str, CapabilityAvailability]
    macros: dict[str, CapabilityAvailability]
    plugin_capabilities: dict[str, CapabilityAvailability]
    policy_restrictions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "profile_id", str(EntityId(self.profile_id)))
        object.__setattr__(
            self,
            "catia_release",
            _ensure_non_empty(self.catia_release, "catia_release"),
        )
        object.__setattr__(
            self,
            "worker_version",
            _ensure_non_empty(self.worker_version, "worker_version"),
        )
        if self.discovered_at.tzinfo is None:
            raise DomainInvariantError("discovered_at must be timezone-aware.")


@dataclass(slots=True, frozen=True)
class Artifact:
    """Artifact entity tracked by the domain artifact invariants."""

    artifact_id: str
    artifact_class: ArtifactClass
    path: str
    media_type: str
    created_at: datetime
    correlation_id: str
    size_bytes: int | None = None
    sha256: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "artifact_id", str(EntityId(self.artifact_id)))
        object.__setattr__(self, "path", _ensure_non_empty(self.path, "path"))
        object.__setattr__(self, "media_type", _ensure_non_empty(self.media_type, "media_type"))
        object.__setattr__(self, "correlation_id", str(CorrelationId(self.correlation_id)))
        if self.created_at.tzinfo is None:
            raise DomainInvariantError("created_at must be timezone-aware.")


@dataclass(slots=True, frozen=True)
class JobItem:
    """Job item execution entity."""

    item_id: str
    state: JobState
    input_ref: str
    started_at: datetime | None = None
    completed_at: datetime | None = None
    result: dict[str, Any] = field(default_factory=dict)
    artifacts: tuple[Artifact, ...] = ()
    warnings: tuple[str, ...] = ()
    error_code: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "item_id", str(EntityId(self.item_id)))
        object.__setattr__(self, "input_ref", _ensure_non_empty(self.input_ref, "input_ref"))
        if self.started_at and self.started_at.tzinfo is None:
            raise DomainInvariantError("started_at must be timezone-aware when provided.")
        if self.completed_at and self.completed_at.tzinfo is None:
            raise DomainInvariantError("completed_at must be timezone-aware when provided.")
        if self.started_at and self.completed_at and self.completed_at < self.started_at:
            raise DomainInvariantError("completed_at must be greater than or equal to started_at.")


@dataclass(slots=True, frozen=True)
class Job:
    """Job aggregate entity with item-level execution data."""

    job_id: str
    correlation_id: str
    state: JobState
    risk_class: RiskClass
    created_at: datetime
    updated_at: datetime
    items: tuple[JobItem, ...]
    metadata: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "job_id", str(EntityId(self.job_id)))
        object.__setattr__(self, "correlation_id", str(CorrelationId(self.correlation_id)))
        if self.created_at.tzinfo is None or self.updated_at.tzinfo is None:
            raise DomainInvariantError("created_at and updated_at must be timezone-aware.")
        if self.updated_at < self.created_at:
            raise DomainInvariantError("updated_at must be greater than or equal to created_at.")
        if not self.items:
            raise DomainInvariantError("job must contain at least one item.")


@dataclass(slots=True, frozen=True)
class ApprovalRequest:
    """Approval request for guarded writes."""

    request_id: str
    correlation_id: str
    requested_at: datetime
    requested_by: str
    risk_class: RiskClass
    proposed_actions: tuple[str, ...]
    affected_files: tuple[str, ...]
    backup_artifacts: tuple[Artifact, ...] = ()
    notes: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "request_id", str(EntityId(self.request_id)))
        object.__setattr__(self, "correlation_id", str(CorrelationId(self.correlation_id)))
        object.__setattr__(
            self,
            "requested_by",
            _ensure_non_empty(self.requested_by, "requested_by"),
        )
        if self.requested_at.tzinfo is None:
            raise DomainInvariantError("requested_at must be timezone-aware.")
        if self.notes is not None and not self.notes.strip():
            raise DomainInvariantError("notes must be None or a non-empty string.")


@dataclass(slots=True, frozen=True)
class ApprovalDecision:
    """Approval decision bound to an approval request."""

    request_id: str
    correlation_id: str
    decided_at: datetime
    decided_by: str
    decision: ApprovalDecisionType
    reason: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "request_id", str(EntityId(self.request_id)))
        object.__setattr__(self, "correlation_id", str(CorrelationId(self.correlation_id)))
        object.__setattr__(self, "decided_by", _ensure_non_empty(self.decided_by, "decided_by"))
        if self.decided_at.tzinfo is None:
            raise DomainInvariantError("decided_at must be timezone-aware.")
        if self.reason is not None and not self.reason.strip():
            raise DomainInvariantError("reason must be None or a non-empty string.")
