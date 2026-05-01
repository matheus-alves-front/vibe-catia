"""Capability normalization helpers for domain-level semantics."""

from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone
from typing import Any

from .entities import CapabilityAvailability, CapabilityProfile
from .exceptions import DomainInvariantError
from .value_objects import CapabilityKey, EntityId


def normalize_capability_key(raw_key: str) -> str:
    """Normalize a raw capability key into canonical token format."""
    return str(CapabilityKey(raw_key))


def _coerce_bool(value: Any, *, field_name: str) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        normalized = value.strip().lower()
        if normalized in {"true", "1", "yes", "y"}:
            return True
        if normalized in {"false", "0", "no", "n"}:
            return False
    raise DomainInvariantError(f"{field_name} must be a boolean-compatible value.")


def normalize_capability_availability(
    raw: CapabilityAvailability | Mapping[str, Any],
) -> CapabilityAvailability:
    """Normalize raw capability availability payload to domain entity."""
    if isinstance(raw, CapabilityAvailability):
        return raw

    reason_raw = raw.get("reason")
    reason = None
    if reason_raw is not None:
        reason = str(reason_raw).strip() or None

    return CapabilityAvailability(
        supported_by_product=_coerce_bool(
            raw.get("supported_by_product"),
            field_name="supported_by_product",
        ),
        available_on_host=_coerce_bool(
            raw.get("available_on_host"),
            field_name="available_on_host",
        ),
        usable_in_session=_coerce_bool(
            raw.get("usable_in_session"),
            field_name="usable_in_session",
        ),
        reason=reason,
    )


def normalize_capability_map(
    raw_map: Mapping[str, CapabilityAvailability | Mapping[str, Any]],
) -> dict[str, CapabilityAvailability]:
    """Normalize a capability dictionary into canonical key/value entities."""
    normalized: dict[str, CapabilityAvailability] = {}
    for raw_key, raw_value in raw_map.items():
        key = normalize_capability_key(raw_key)
        normalized[key] = normalize_capability_availability(raw_value)
    return normalized


def normalize_capability_profile(raw: CapabilityProfile | Mapping[str, Any]) -> CapabilityProfile:
    """Normalize a full capability profile payload into domain entity."""
    if isinstance(raw, CapabilityProfile):
        return raw

    discovered_at_raw = raw.get("discovered_at")
    if isinstance(discovered_at_raw, datetime):
        discovered_at = discovered_at_raw
    elif isinstance(discovered_at_raw, str):
        discovered_at = datetime.fromisoformat(discovered_at_raw)
    else:
        raise DomainInvariantError("discovered_at must be datetime or ISO-8601 string.")

    if discovered_at.tzinfo is None:
        discovered_at = discovered_at.replace(tzinfo=timezone.utc)

    workbenches_raw = raw.get("workbenches", {})
    exports_raw = raw.get("export_formats", {})
    macros_raw = raw.get("macros", {})
    plugins_raw = raw.get("plugin_capabilities", {})

    if not isinstance(workbenches_raw, Mapping):
        raise DomainInvariantError("workbenches must be a mapping.")
    if not isinstance(exports_raw, Mapping):
        raise DomainInvariantError("export_formats must be a mapping.")
    if not isinstance(macros_raw, Mapping):
        raise DomainInvariantError("macros must be a mapping.")
    if not isinstance(plugins_raw, Mapping):
        raise DomainInvariantError("plugin_capabilities must be a mapping.")

    restrictions_raw = raw.get("policy_restrictions", ())
    if not isinstance(restrictions_raw, (list, tuple)):
        raise DomainInvariantError("policy_restrictions must be a list or tuple.")
    restrictions = tuple(str(item).strip() for item in restrictions_raw if str(item).strip())

    profile_id = str(EntityId(str(raw.get("profile_id", ""))))
    catia_release = str(raw.get("catia_release", "")).strip()
    worker_version = str(raw.get("worker_version", "")).strip()
    if not catia_release:
        raise DomainInvariantError("catia_release must not be empty.")
    if not worker_version:
        raise DomainInvariantError("worker_version must not be empty.")

    return CapabilityProfile(
        profile_id=profile_id,
        catia_release=catia_release,
        worker_version=worker_version,
        discovered_at=discovered_at,
        workbenches=normalize_capability_map(workbenches_raw),
        export_formats=normalize_capability_map(exports_raw),
        macros=normalize_capability_map(macros_raw),
        plugin_capabilities=normalize_capability_map(plugins_raw),
        policy_restrictions=restrictions,
    )
