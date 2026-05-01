"""Capability refresh handshake models and provider protocol."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Protocol

from .errors import WorkerProtocolError


def _ensure_non_empty(value: str, *, field_name: str) -> str:
    candidate = value.strip()
    if not candidate:
        raise WorkerProtocolError(
            f"{field_name} must not be empty.",
            code="invalid_capability_handshake",
        )
    return candidate


@dataclass(frozen=True, slots=True)
class CapabilityRefreshRequest:
    """Worker capability refresh request from client/dispatcher boundary."""

    correlation_id: str
    worker_version: str
    requested_at: datetime
    force_refresh: bool = False
    last_known_profile_id: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "correlation_id",
            _ensure_non_empty(self.correlation_id, field_name="correlation_id"),
        )
        object.__setattr__(
            self,
            "worker_version",
            _ensure_non_empty(self.worker_version, field_name="worker_version"),
        )
        if self.requested_at.tzinfo is None:
            raise WorkerProtocolError(
                "requested_at must be timezone-aware.",
                code="invalid_capability_handshake",
            )
        if self.last_known_profile_id is not None:
            object.__setattr__(
                self,
                "last_known_profile_id",
                _ensure_non_empty(
                    self.last_known_profile_id,
                    field_name="last_known_profile_id",
                ),
            )


@dataclass(frozen=True, slots=True)
class CapabilityRefreshResponse:
    """Worker capability refresh response with refresh result metadata."""

    correlation_id: str
    worker_version: str
    capability_profile_id: str
    refreshed: bool
    responded_at: datetime
    reason: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "correlation_id",
            _ensure_non_empty(self.correlation_id, field_name="correlation_id"),
        )
        object.__setattr__(
            self,
            "worker_version",
            _ensure_non_empty(self.worker_version, field_name="worker_version"),
        )
        object.__setattr__(
            self,
            "capability_profile_id",
            _ensure_non_empty(
                self.capability_profile_id,
                field_name="capability_profile_id",
            ),
        )
        if self.responded_at.tzinfo is None:
            raise WorkerProtocolError(
                "responded_at must be timezone-aware.",
                code="invalid_capability_handshake",
            )
        if self.reason is not None and not self.reason.strip():
            raise WorkerProtocolError(
                "reason must be None or non-empty.",
                code="invalid_capability_handshake",
            )


class CapabilityRefreshProvider(Protocol):
    """Provider protocol for capability refresh handshake handling."""

    def refresh_capabilities(
        self,
        request: CapabilityRefreshRequest,
    ) -> CapabilityRefreshResponse:
        """Refresh capability profile and return normalized handshake response."""


def perform_capability_refresh_handshake(
    provider: CapabilityRefreshProvider,
    *,
    correlation_id: str,
    worker_version: str,
    force_refresh: bool = False,
    last_known_profile_id: str | None = None,
) -> CapabilityRefreshResponse:
    """Perform capability refresh handshake through provider protocol."""
    request = CapabilityRefreshRequest(
        correlation_id=correlation_id,
        worker_version=worker_version,
        requested_at=datetime.now(tz=timezone.utc),
        force_refresh=force_refresh,
        last_known_profile_id=last_known_profile_id,
    )
    response = provider.refresh_capabilities(request)
    if response.correlation_id != request.correlation_id:
        raise WorkerProtocolError(
            "Capability refresh correlation_id mismatch.",
            code="capability_handshake_correlation_mismatch",
        )
    return response
