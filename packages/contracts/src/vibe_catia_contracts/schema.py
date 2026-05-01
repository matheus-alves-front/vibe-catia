"""Schema export helpers for contract models."""

from __future__ import annotations

from typing import Any

from .base import ContractModel


def export_model_schema(model_cls: type[ContractModel]) -> dict[str, Any]:
    """Export schema for a single contract model."""
    model_json_schema = getattr(model_cls, "model_json_schema", None)
    if callable(model_json_schema):
        return model_json_schema()
    return model_cls.schema()


def export_schema_bundle(model_classes: list[type[ContractModel]]) -> dict[str, dict[str, Any]]:
    """Export schemas for multiple contract models."""
    return {
        model_cls.__name__: export_model_schema(model_cls)
        for model_cls in model_classes
    }
