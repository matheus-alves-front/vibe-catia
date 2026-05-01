"""Naming rules for transport-neutral worker operation names."""

from __future__ import annotations

import re

from .errors import InvalidOperationNameError

OPERATION_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$")


def is_valid_operation_name(operation_name: str) -> bool:
    """Return whether operation name follows canonical dotted-snake format."""
    return OPERATION_NAME_PATTERN.fullmatch(operation_name) is not None


def validate_operation_name(operation_name: str) -> str:
    """Validate operation name and return unchanged value when valid."""
    candidate = operation_name.strip()
    if not is_valid_operation_name(candidate):
        raise InvalidOperationNameError(operation_name)
    return candidate


def split_operation_name(operation_name: str) -> tuple[str, ...]:
    """Split operation name into normalized path segments."""
    return tuple(validate_operation_name(operation_name).split("."))


def operation_domain(operation_name: str) -> str:
    """Return operation domain from canonical operation name."""
    return split_operation_name(operation_name)[0]
