"""Protocol conformance checks for worker protocol abstractions."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
WORKER_PROTOCOL_SRC = ROOT / "packages" / "worker_protocol" / "src"
if str(WORKER_PROTOCOL_SRC) not in sys.path:
    sys.path.insert(0, str(WORKER_PROTOCOL_SRC))

from vibe_catia_worker_protocol import (  # noqa: E402
    RegistryBackedWorkerDispatcher,
    WorkerError,
    WorkerOperationRequestEnvelope,
    WorkerOperationResultEnvelope,
    WorkerProtocolClient,
    WorkerProtocolError,
    WorkerTiming,
    build_default_worker_operation_registry,
    is_valid_operation_name,
    perform_capability_refresh_handshake,
    validate_operation_name,
)
from vibe_catia_worker_protocol.dispatcher import WorkerAdapterLifecycleHook  # noqa: E402
from vibe_catia_worker_protocol.handshake import (  # noqa: E402
    CapabilityRefreshRequest,
    CapabilityRefreshResponse,
)
from vibe_catia_worker_protocol.registry import (  # noqa: E402
    WorkerOperationRegistry,
    WorkerOperationSpec,
)


class RecordingHook(WorkerAdapterLifecycleHook):
    """Lifecycle hook that records callback order for assertions."""

    def __init__(self) -> None:
        self.events: list[str] = []

    def before_dispatch(self, request: WorkerOperationRequestEnvelope) -> None:
        self.events.append(f"before:{request.operation}")

    def after_dispatch(
        self,
        request: WorkerOperationRequestEnvelope,
        result: WorkerOperationResultEnvelope,
    ) -> None:
        self.events.append(f"after:{request.operation}:{result.correlation_id}")

    def on_dispatch_error(
        self,
        request: WorkerOperationRequestEnvelope,
        error: Exception,
    ) -> None:
        self.events.append(f"error:{request.operation}:{type(error).__name__}")


class StubCapabilityRefreshProvider:
    """Deterministic provider for capability refresh handshake tests."""

    def __init__(self, *, mismatch_correlation: bool = False) -> None:
        self.mismatch_correlation = mismatch_correlation

    def refresh_capabilities(
        self,
        request: CapabilityRefreshRequest,
    ) -> CapabilityRefreshResponse:
        correlation_id = request.correlation_id
        if self.mismatch_correlation:
            correlation_id = "wrong-correlation"
        return CapabilityRefreshResponse(
            correlation_id=correlation_id,
            worker_version=request.worker_version,
            capability_profile_id="profile-001",
            refreshed=True,
            responded_at=datetime.now(tz=timezone.utc),
        )


def _ok_handler(request: WorkerOperationRequestEnvelope) -> WorkerOperationResultEnvelope:
    started_at = request.requested_at
    completed_at = started_at + timedelta(milliseconds=5)
    return WorkerOperationResultEnvelope(
        operation=request.operation,
        ok=True,
        correlation_id=request.correlation.correlation_id,
        data={"echo": request.payload.get("value")},
        timing=WorkerTiming(started_at=started_at, completed_at=completed_at),
    )


def _mismatch_correlation_handler(
    request: WorkerOperationRequestEnvelope,
) -> WorkerOperationResultEnvelope:
    del request
    return WorkerOperationResultEnvelope(
        operation="session.ping",
        ok=True,
        correlation_id="wrong-correlation",
        data={},
    )


class WorkerProtocolConformanceTests(unittest.TestCase):
    def test_operation_naming_rules(self) -> None:
        self.assertTrue(is_valid_operation_name("session.ping"))
        self.assertTrue(is_valid_operation_name("product.scan_structure"))
        self.assertFalse(is_valid_operation_name("session"))
        self.assertFalse(is_valid_operation_name("Session.Ping"))
        self.assertEqual(validate_operation_name("session.ping"), "session.ping")
        with self.assertRaises(WorkerProtocolError):
            validate_operation_name("invalid name")

    def test_registry_rejects_duplicates(self) -> None:
        registry = WorkerOperationRegistry()
        spec = WorkerOperationSpec(
            name="session.ping",
            description="Ping session.",
            requires_session=False,
            mutates_state=False,
            supports_dry_run=True,
        )
        registry.register(spec)
        with self.assertRaises(WorkerProtocolError):
            registry.register(spec)

    def test_dispatcher_and_client_success_with_hooks(self) -> None:
        registry = build_default_worker_operation_registry()
        dispatcher = RegistryBackedWorkerDispatcher(registry=registry)
        dispatcher.register_handler("session.ping", _ok_handler)
        hook = RecordingHook()
        client = WorkerProtocolClient(dispatcher=dispatcher, hooks=(hook,))

        result = client.execute(
            operation="session.ping",
            payload={"value": "ok"},
            correlation_id="corr-001",
        )

        self.assertTrue(result.ok)
        self.assertEqual(result.correlation_id, "corr-001")
        self.assertEqual(result.data["echo"], "ok")
        self.assertEqual(hook.events[0], "before:session.ping")
        self.assertEqual(hook.events[1], "after:session.ping:corr-001")

    def test_client_enforces_correlation_propagation(self) -> None:
        registry = build_default_worker_operation_registry()
        dispatcher = RegistryBackedWorkerDispatcher(registry=registry)
        dispatcher.register_handler("session.ping", _mismatch_correlation_handler)
        hook = RecordingHook()
        client = WorkerProtocolClient(dispatcher=dispatcher, hooks=(hook,))

        with self.assertRaises(WorkerProtocolError):
            client.execute(
                operation="session.ping",
                payload={},
                correlation_id="corr-002",
            )
        self.assertIn("error:session.ping:WorkerProtocolError", hook.events)

    def test_dispatcher_requires_registered_handler(self) -> None:
        registry = build_default_worker_operation_registry()
        dispatcher = RegistryBackedWorkerDispatcher(registry=registry)
        client = WorkerProtocolClient(dispatcher=dispatcher)

        with self.assertRaises(WorkerProtocolError):
            client.execute(
                operation="session.ping",
                payload={},
                correlation_id="corr-003",
            )

    def test_capability_refresh_handshake_success(self) -> None:
        provider = StubCapabilityRefreshProvider()
        response = perform_capability_refresh_handshake(
            provider,
            correlation_id="corr-004",
            worker_version="0.1.0",
            force_refresh=True,
        )
        self.assertEqual(response.correlation_id, "corr-004")
        self.assertTrue(response.refreshed)

    def test_capability_refresh_handshake_rejects_correlation_mismatch(self) -> None:
        provider = StubCapabilityRefreshProvider(mismatch_correlation=True)
        with self.assertRaises(WorkerProtocolError):
            perform_capability_refresh_handshake(
                provider,
                correlation_id="corr-005",
                worker_version="0.1.0",
            )

    def test_result_envelope_requires_error_when_failed(self) -> None:
        with self.assertRaises(WorkerProtocolError):
            WorkerOperationResultEnvelope(
                operation="session.ping",
                ok=False,
                correlation_id="corr-006",
                data={},
            )

        result = WorkerOperationResultEnvelope(
            operation="session.ping",
            ok=False,
            correlation_id="corr-006",
            error=WorkerError(code="boom", message="failure"),
        )
        self.assertFalse(result.ok)


if __name__ == "__main__":
    unittest.main()
