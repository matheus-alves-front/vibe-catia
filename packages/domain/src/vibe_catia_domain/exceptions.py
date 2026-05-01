"""Domain exception hierarchy."""

from __future__ import annotations


class DomainError(ValueError):
    """Base domain-layer error with optional stable error code."""

    def __init__(self, message: str, *, code: str = "domain_error") -> None:
        super().__init__(message)
        self.code = code


class DomainInvariantError(DomainError):
    """Raised when a domain invariant is violated."""

    def __init__(self, message: str) -> None:
        super().__init__(message, code="domain_invariant_violation")


class ArtifactInvariantError(DomainInvariantError):
    """Raised for invalid artifact entity shape or values."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.code = "artifact_invariant_violation"


class InvalidJobTransitionError(DomainInvariantError):
    """Raised when a job state transition is not allowed."""

    def __init__(self, from_state: str, to_state: str) -> None:
        super().__init__(f"Invalid job transition: {from_state!r} -> {to_state!r}.")
        self.code = "invalid_job_transition"


class ApprovalInvariantError(DomainInvariantError):
    """Raised when approval request/decision invariants are invalid."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.code = "approval_invariant_violation"


class UnsupportedResultClassificationError(DomainError):
    """Raised when result classification input is logically inconsistent."""

    def __init__(self, message: str) -> None:
        super().__init__(message, code="unsupported_result_classification")
