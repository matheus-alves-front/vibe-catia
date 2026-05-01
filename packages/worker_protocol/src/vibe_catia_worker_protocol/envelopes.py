"""Worker protocol envelopes for requests, results, timing, and warnings."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Mapping

from .errors import WorkerProtocolError
from .operation_names import validate_operation_name


def _utc_now() -> datetime:
    return datetime.now(tz=timezone.utc)


def _ensure_non_empty(value: str, *, field_name: str) -> str:
    candidate = value.strip()
    if not candidate:
        raise WorkerProtocolError(
            f"{field_name} must not be empty.",
            code="invalid_envelope",
        )
    return candidate


@dataclass(frozen=True, slots=True)
class WorkerWarning:
    """Non-fatal worker warning envelope."""

    code: str
    message: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", _ensure_non_empty(self.code, field_name="code"))
        object.__setattr__(
            self,
            "message",
            _ensure_non_empty(self.message, field_name="message"),
        )


@dataclass(frozen=True, slots=True)
class WorkerError:
    """Fatal worker error envelope."""

    code: str
    message: str
    retryable: bool = False
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", _ensure_non_empty(self.code, field_name="code"))
        object.__setattr__(
            self,
            "message",
            _ensure_non_empty(self.message, field_name="message"),
        )


@dataclass(frozen=True, slots=True)
class WorkerTiming:
    """Worker timing metadata attached to operation result."""

    started_at: datetime
    completed_at: datetime
    queue_wait_ms: int | None = None

    def __post_init__(self) -> None:
        if self.started_at.tzinfo is None or self.completed_at.tzinfo is None:
            raise WorkerProtocolError(
                "WorkerTiming timestamps must be timezone-aware.",
                code="invalid_timing",
            )
        if self.completed_at < self.started_at:
            raise WorkerProtocolError(
                "WorkerTiming completed_at must be >= started_at.",
                code="invalid_timing",
            )
        if self.queue_wait_ms is not None and self.queue_wait_ms < 0:
            raise WorkerProtocolError(
                "WorkerTiming queue_wait_ms must be >= 0.",
                code="invalid_timing",
            )

    @property
    def execution_ms(self) -> int:
        """Return operation execution time in milliseconds."""
        elapsed = self.completed_at - self.started_at
        return int(elapsed.total_seconds() * 1000)


@dataclass(frozen=True, slots=True)
class CorrelationContext:
    """Correlation IDs propagated through worker protocol boundary."""

    correlation_id: str
    causation_id: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "correlation_id",
            _ensure_non_empty(self.correlation_id, field_name="correlation_id"),
        )
        if self.causation_id is not None:
            object.__setattr__(
                self,
                "causation_id",
                _ensure_non_empty(self.causation_id, field_name="causation_id"),
            )


@dataclass(frozen=True, slots=True)
class WorkerOperationRequestEnvelope:
    """Transport-neutral request envelope sent to worker dispatchers."""

    operation: str
    payload: Mapping[str, Any]
    correlation: CorrelationContext
    timeout_seconds: int | None = None
    requested_at: datetime = field(default_factory=_utc_now)

    def __post_init__(self) -> None:
        object.__setattr__(self, "operation", validate_operation_name(self.operation))
        if self.timeout_seconds is not None and self.timeout_seconds <= 0:
            raise WorkerProtocolError(
                "timeout_seconds must be > 0 when provided.",
                code="invalid_envelope",
            )
        if self.requested_at.tzinfo is None:
            raise WorkerProtocolError(
                "requested_at must be timezone-aware.",
                code="invalid_envelope",
            )


@dataclass(frozen=True, slots=True)
class WorkerOperationResultEnvelope:
    """Transport-neutral result envelope returned by worker dispatchers."""

    operation: str
    ok: bool
    correlation_id: str
    data: Mapping[str, Any] = field(default_factory=dict)
    warnings: tuple[WorkerWarning, ...] = ()
    logs: tuple[str, ...] = ()
    error: WorkerError | None = None
    timing: WorkerTiming | None = None
    capability_profile_version: str | None = None
    completed_at: datetime = field(default_factory=_utc_now)

    def __post_init__(self) -> None:
        object.__setattr__(self, "operation", validate_operation_name(self.operation))
        object.__setattr__(
            self,
            "correlation_id",
            _ensure_non_empty(self.correlation_id, field_name="correlation_id"),
        )
        if self.ok and self.error is not None:
            raise WorkerProtocolError(
                "Successful result must not include error payload.",
                code="invalid_envelope",
            )
        if not self.ok and self.error is None:
            raise WorkerProtocolError(
                "Failed result must include error payload.",
                code="invalid_envelope",
            )
        if self.completed_at.tzinfo is None:
            raise WorkerProtocolError(
                "completed_at must be timezone-aware.",
                code="invalid_envelope",
            )
