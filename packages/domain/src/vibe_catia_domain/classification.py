"""Result classification helpers for capability-aware execution outcomes."""

from __future__ import annotations

from enum import Enum

from .entities import CapabilityAvailability
from .exceptions import UnsupportedResultClassificationError


class ResultClassification(str, Enum):
    """Normalized execution outcome categories."""

    SUCCESS = "success"
    UNSUPPORTED = "unsupported"
    FAILED = "failed"
    NOT_APPLICABLE = "not_applicable"


def classify_operation_result(
    *,
    applicable: bool,
    capability_supported: bool,
    succeeded: bool,
) -> ResultClassification:
    """Classify execution result while preserving unsupported/not-applicable states."""
    if not applicable:
        return ResultClassification.NOT_APPLICABLE
    if not capability_supported:
        return ResultClassification.UNSUPPORTED
    if succeeded:
        return ResultClassification.SUCCESS
    return ResultClassification.FAILED


def classify_capability_execution_result(
    capability: CapabilityAvailability,
    *,
    applicable: bool,
    succeeded: bool,
) -> ResultClassification:
    """Classify execution using a full capability-availability entity."""
    capability_supported = (
        capability.supported_by_product
        and capability.available_on_host
        and capability.usable_in_session
    )

    classification = classify_operation_result(
        applicable=applicable,
        capability_supported=capability_supported,
        succeeded=succeeded,
    )

    if classification is ResultClassification.SUCCESS and not capability_supported:
        raise UnsupportedResultClassificationError(
            "success classification is invalid when capability is unsupported."
        )
    return classification
