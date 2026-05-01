"""Domain value objects with local invariant checks."""

from __future__ import annotations

from dataclasses import dataclass
import re

from .exceptions import DomainInvariantError

_ENTITY_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{2,127}$")
_CORRELATION_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{2,127}$")
_CAPABILITY_KEY_PATTERN = re.compile(r"^[a-z0-9][a-z0-9._-]{1,127}$")


def _validate_token(raw: str, *, field_name: str, pattern: re.Pattern[str]) -> str:
    candidate = raw.strip()
    if not candidate:
        raise DomainInvariantError(f"{field_name} must not be empty.")
    if pattern.fullmatch(candidate) is None:
        raise DomainInvariantError(
            f"{field_name} contains unsupported characters: {candidate!r}."
        )
    return candidate


@dataclass(frozen=True, slots=True)
class EntityId:
    """Opaque identifier wrapper with constrained token format."""

    value: str

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "value",
            _validate_token(self.value, field_name="entity_id", pattern=_ENTITY_ID_PATTERN),
        )

    def __str__(self) -> str:
        return self.value


@dataclass(frozen=True, slots=True)
class CorrelationId:
    """Correlation ID value object for cross-layer traceability."""

    value: str

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "value",
            _validate_token(
                self.value,
                field_name="correlation_id",
                pattern=_CORRELATION_ID_PATTERN,
            ),
        )

    def __str__(self) -> str:
        return self.value


@dataclass(frozen=True, slots=True)
class CapabilityKey:
    """Normalized capability key token used across capability maps."""

    value: str

    def __post_init__(self) -> None:
        normalized = self.value.strip().lower().replace(" ", "_")
        normalized = re.sub(r"[^a-z0-9._-]", "_", normalized)
        normalized = re.sub(r"[_\.-]{2,}", "_", normalized)
        if _CAPABILITY_KEY_PATTERN.fullmatch(normalized) is None:
            raise DomainInvariantError(
                f"capability_key must match {_CAPABILITY_KEY_PATTERN.pattern!r}: {normalized!r}"
            )
        object.__setattr__(self, "value", normalized)

    def __str__(self) -> str:
        return self.value
