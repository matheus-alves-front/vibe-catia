"""Worker protocol error hierarchy."""

from __future__ import annotations


class WorkerProtocolError(RuntimeError):
    """Base error for worker-protocol violations."""

    def __init__(self, message: str, *, code: str = "worker_protocol_error") -> None:
        super().__init__(message)
        self.code = code


class InvalidOperationNameError(WorkerProtocolError):
    """Raised when operation names violate naming rules."""

    def __init__(self, operation_name: str) -> None:
        super().__init__(
            f"Invalid worker operation name: {operation_name!r}.",
            code="invalid_operation_name",
        )
        self.operation_name = operation_name


class DuplicateOperationError(WorkerProtocolError):
    """Raised when duplicate operation names are registered."""

    def __init__(self, operation_name: str) -> None:
        super().__init__(
            f"Operation already registered: {operation_name!r}.",
            code="duplicate_operation",
        )
        self.operation_name = operation_name


class UnknownOperationError(WorkerProtocolError):
    """Raised when operation lookup fails for registry or dispatcher."""

    def __init__(self, operation_name: str) -> None:
        super().__init__(
            f"Unknown worker operation: {operation_name!r}.",
            code="unknown_operation",
        )
        self.operation_name = operation_name
