"""Worker operation registry and canonical operation catalog."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

from .errors import DuplicateOperationError, UnknownOperationError, WorkerProtocolError
from .operation_names import operation_domain, validate_operation_name


@dataclass(frozen=True, slots=True)
class WorkerOperationSpec:
    """Specification for one worker operation in registry catalog."""

    name: str
    description: str
    requires_session: bool
    mutates_state: bool
    supports_dry_run: bool
    capability_tags: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "name", validate_operation_name(self.name))
        if not self.description.strip():
            raise WorkerProtocolError(
                "WorkerOperationSpec description must not be empty.",
                code="invalid_operation_spec",
            )


DEFAULT_WORKER_OPERATION_SPECS: tuple[WorkerOperationSpec, ...] = (
    WorkerOperationSpec(
        name="environment.snapshot",
        description="Capture environment and capability snapshot.",
        requires_session=False,
        mutates_state=False,
        supports_dry_run=True,
        capability_tags=("environment", "capability"),
    ),
    WorkerOperationSpec(
        name="capability.refresh",
        description="Refresh runtime capability profile and cache.",
        requires_session=False,
        mutates_state=False,
        supports_dry_run=True,
        capability_tags=("capability",),
    ),
    WorkerOperationSpec(
        name="session.ping",
        description="Check worker session liveness.",
        requires_session=False,
        mutates_state=False,
        supports_dry_run=True,
        capability_tags=("session",),
    ),
    WorkerOperationSpec(
        name="session.start",
        description="Start CATIA worker session.",
        requires_session=False,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("session",),
    ),
    WorkerOperationSpec(
        name="session.attach",
        description="Attach to existing CATIA session.",
        requires_session=False,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("session",),
    ),
    WorkerOperationSpec(
        name="session.recover",
        description="Recover stale or broken CATIA session.",
        requires_session=False,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("session",),
    ),
    WorkerOperationSpec(
        name="session.shutdown",
        description="Shutdown CATIA worker session.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("session",),
    ),
    WorkerOperationSpec(
        name="session.health",
        description="Read worker and CATIA session health diagnostics.",
        requires_session=False,
        mutates_state=False,
        supports_dry_run=True,
        capability_tags=("session",),
    ),
    WorkerOperationSpec(
        name="document.open",
        description="Open CATIA document path.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("document",),
    ),
    WorkerOperationSpec(
        name="document.save",
        description="Save active CATIA document.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("document",),
    ),
    WorkerOperationSpec(
        name="document.save_as",
        description="Save active CATIA document as new path.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("document",),
    ),
    WorkerOperationSpec(
        name="document.close",
        description="Close CATIA document handle.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=False,
        capability_tags=("document",),
    ),
    WorkerOperationSpec(
        name="product.scan_structure",
        description="Scan CATProduct dependency tree.",
        requires_session=True,
        mutates_state=False,
        supports_dry_run=True,
        capability_tags=("product",),
    ),
    WorkerOperationSpec(
        name="part.scan_health",
        description="Scan CATPart feature/update health.",
        requires_session=True,
        mutates_state=False,
        supports_dry_run=True,
        capability_tags=("part",),
    ),
    WorkerOperationSpec(
        name="export.run",
        description="Execute export flow for supported format.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=True,
        capability_tags=("export",),
    ),
    WorkerOperationSpec(
        name="macro.execute",
        description="Execute approved macro through macro bridge.",
        requires_session=True,
        mutates_state=True,
        supports_dry_run=True,
        capability_tags=("macro",),
    ),
)


class WorkerOperationRegistry:
    """In-memory worker operation registry with deterministic snapshots."""

    def __init__(self, specs: Iterable[WorkerOperationSpec] = ()) -> None:
        self._specs: dict[str, WorkerOperationSpec] = {}
        for spec in specs:
            self.register(spec)

    def register(self, spec: WorkerOperationSpec) -> None:
        """Register one operation spec and enforce unique names."""
        if spec.name in self._specs:
            raise DuplicateOperationError(spec.name)
        self._specs[spec.name] = spec

    def get(self, operation_name: str) -> WorkerOperationSpec:
        """Resolve operation spec by name."""
        normalized = validate_operation_name(operation_name)
        try:
            return self._specs[normalized]
        except KeyError as exc:
            raise UnknownOperationError(normalized) from exc

    def has(self, operation_name: str) -> bool:
        """Return whether operation exists in registry."""
        normalized = validate_operation_name(operation_name)
        return normalized in self._specs

    def list(self) -> tuple[WorkerOperationSpec, ...]:
        """List operation specs sorted by operation name."""
        return tuple(sorted(self._specs.values(), key=lambda item: item.name))

    def list_by_domain(self) -> dict[str, tuple[WorkerOperationSpec, ...]]:
        """List operation specs grouped by first operation segment."""
        grouped: dict[str, list[WorkerOperationSpec]] = {}
        for spec in self.list():
            domain = operation_domain(spec.name)
            grouped.setdefault(domain, []).append(spec)
        return {domain: tuple(items) for domain, items in grouped.items()}

    def snapshot_for_json(self) -> list[dict[str, Any]]:
        """Return deterministic registry snapshot payload for snapshot tests/docs."""
        payload: list[dict[str, Any]] = []
        for spec in self.list():
            payload.append(
                {
                    "name": spec.name,
                    "description": spec.description,
                    "requires_session": spec.requires_session,
                    "mutates_state": spec.mutates_state,
                    "supports_dry_run": spec.supports_dry_run,
                    "capability_tags": list(spec.capability_tags),
                }
            )
        return payload


def build_default_worker_operation_registry() -> WorkerOperationRegistry:
    """Build default registry using canonical operation specs."""
    return WorkerOperationRegistry(DEFAULT_WORKER_OPERATION_SPECS)
