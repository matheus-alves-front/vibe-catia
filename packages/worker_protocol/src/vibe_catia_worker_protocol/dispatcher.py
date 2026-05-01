"""Transport-neutral worker dispatcher and client abstractions."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Protocol, runtime_checkable

from .envelopes import (
    CorrelationContext,
    WorkerOperationRequestEnvelope,
    WorkerOperationResultEnvelope,
)
from .errors import UnknownOperationError, WorkerProtocolError
from .operation_names import validate_operation_name
from .registry import WorkerOperationRegistry


@runtime_checkable
class WorkerOperationHandler(Protocol):
    """Callable protocol for worker operation handlers."""

    def __call__(
        self,
        request: WorkerOperationRequestEnvelope,
    ) -> WorkerOperationResultEnvelope:
        """Execute one worker operation request."""


@runtime_checkable
class WorkerAdapterLifecycleHook(Protocol):
    """Lifecycle hook protocol around worker dispatch execution."""

    def before_dispatch(self, request: WorkerOperationRequestEnvelope) -> None:
        """Called before operation dispatch."""

    def after_dispatch(
        self,
        request: WorkerOperationRequestEnvelope,
        result: WorkerOperationResultEnvelope,
    ) -> None:
        """Called after successful operation dispatch."""

    def on_dispatch_error(
        self,
        request: WorkerOperationRequestEnvelope,
        error: Exception,
    ) -> None:
        """Called when operation dispatch raises exception."""


@runtime_checkable
class WorkerDispatcher(Protocol):
    """Transport-neutral worker dispatcher interface."""

    def execute(
        self,
        request: WorkerOperationRequestEnvelope,
    ) -> WorkerOperationResultEnvelope:
        """Dispatch one operation request and return result envelope."""


@runtime_checkable
class WorkerClient(Protocol):
    """Worker client abstraction used by application/interface layers."""

    def execute(
        self,
        *,
        operation: str,
        payload: Mapping[str, Any],
        correlation_id: str,
        timeout_seconds: int | None = None,
        causation_id: str | None = None,
    ) -> WorkerOperationResultEnvelope:
        """Execute one worker operation through dispatcher abstraction."""


class NoOpWorkerAdapterLifecycleHook:
    """Default lifecycle hook implementation with no side effects."""

    def before_dispatch(self, request: WorkerOperationRequestEnvelope) -> None:
        del request

    def after_dispatch(
        self,
        request: WorkerOperationRequestEnvelope,
        result: WorkerOperationResultEnvelope,
    ) -> None:
        del request
        del result

    def on_dispatch_error(
        self,
        request: WorkerOperationRequestEnvelope,
        error: Exception,
    ) -> None:
        del request
        del error


class RegistryBackedWorkerDispatcher:
    """Worker dispatcher backed by operation registry and handler map."""

    def __init__(self, *, registry: WorkerOperationRegistry) -> None:
        self._registry = registry
        self._handlers: dict[str, WorkerOperationHandler] = {}

    def register_handler(
        self,
        operation_name: str,
        handler: WorkerOperationHandler,
    ) -> None:
        """Register handler for one known operation name."""
        normalized = validate_operation_name(operation_name)
        self._registry.get(normalized)
        self._handlers[normalized] = handler

    def execute(
        self,
        request: WorkerOperationRequestEnvelope,
    ) -> WorkerOperationResultEnvelope:
        """Dispatch operation request through registered handler."""
        self._registry.get(request.operation)
        try:
            handler = self._handlers[request.operation]
        except KeyError as exc:
            raise UnknownOperationError(request.operation) from exc
        result = handler(request)
        if result.operation != request.operation:
            raise WorkerProtocolError(
                "Handler returned mismatched operation name.",
                code="dispatcher_operation_mismatch",
            )
        return result


class WorkerProtocolClient:
    """Worker client implementation with lifecycle hooks and correlation checks."""

    def __init__(
        self,
        *,
        dispatcher: WorkerDispatcher,
        hooks: tuple[WorkerAdapterLifecycleHook, ...] = (),
    ) -> None:
        self._dispatcher = dispatcher
        self._hooks = hooks or (NoOpWorkerAdapterLifecycleHook(),)

    def execute(
        self,
        *,
        operation: str,
        payload: Mapping[str, Any],
        correlation_id: str,
        timeout_seconds: int | None = None,
        causation_id: str | None = None,
    ) -> WorkerOperationResultEnvelope:
        """Execute operation request and enforce correlation propagation."""
        request = WorkerOperationRequestEnvelope(
            operation=operation,
            payload=payload,
            correlation=CorrelationContext(
                correlation_id=correlation_id,
                causation_id=causation_id,
            ),
            timeout_seconds=timeout_seconds,
        )

        for hook in self._hooks:
            hook.before_dispatch(request)

        try:
            result = self._dispatcher.execute(request)
        except Exception as exc:
            for hook in self._hooks:
                hook.on_dispatch_error(request, exc)
            raise

        if result.correlation_id != request.correlation.correlation_id:
            mismatch_error = WorkerProtocolError(
                "Result correlation_id must match request correlation_id.",
                code="dispatcher_correlation_mismatch",
            )
            for hook in self._hooks:
                hook.on_dispatch_error(request, mismatch_error)
            raise mismatch_error

        for hook in self._hooks:
            hook.after_dispatch(request, result)
        return result
