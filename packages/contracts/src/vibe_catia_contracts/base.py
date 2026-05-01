"""Contract model base built on top of pydantic BaseModel."""

from __future__ import annotations

from pathlib import Path
import json
import sys
from typing import Any, TypeAlias, cast


def _load_pydantic() -> tuple[type, type, Any, bool]:
    """Load pydantic symbols, using local vendor fallback when needed."""
    try:
        from pydantic import BaseModel, ValidationError  # type: ignore
        try:
            from pydantic import ConfigDict  # type: ignore
        except Exception:
            ConfigDict = None
        return BaseModel, ValidationError, ConfigDict, True
    except ModuleNotFoundError:
        vendor_path = (
            Path(__file__).resolve().parents[4]
            / ".vendor"
            / "pydantic_deb"
            / "extracted"
            / "usr"
            / "lib"
            / "python3"
            / "dist-packages"
        )
        if vendor_path.exists() and str(vendor_path) not in sys.path:
            sys.path.insert(0, str(vendor_path))

        from pydantic import BaseModel, ValidationError  # type: ignore

        try:
            from pydantic import ConfigDict  # type: ignore
        except Exception:
            ConfigDict = None

        return BaseModel, ValidationError, ConfigDict, False


BaseModel, _ValidationError, _ConfigDict, _system_pydantic = _load_pydantic()
ContractValidationError: TypeAlias = _ValidationError
_PYDANTIC_V2 = hasattr(BaseModel, "model_validate")


class ContractModel(BaseModel):
    """Base transport model with strict unknown-field rejection."""

    if _ConfigDict is not None and hasattr(BaseModel, "model_validate"):
        model_config = _ConfigDict(extra="forbid")
    else:

        class Config:
            extra = "forbid"

    @classmethod
    def model_validate(cls, payload: Any) -> "ContractModel":
        """Compatibility wrapper for v1/v2 validation APIs."""
        if _PYDANTIC_V2:
            return cast("ContractModel", super(ContractModel, cls).model_validate(payload))
        if hasattr(cls, "parse_obj"):
            return cast("ContractModel", cls.parse_obj(payload))
        return cast("ContractModel", cls(**payload))

    def model_dump(self) -> dict[str, Any]:
        """Compatibility wrapper returning JSON-safe dictionary payload."""
        model_dump_fn = getattr(super(), "model_dump", None)
        if callable(model_dump_fn):
            return cast(dict[str, Any], model_dump_fn(mode="json"))
        return cast(dict[str, Any], json.loads(self.json()))


def using_system_pydantic() -> bool:
    """Return whether system/site pydantic import succeeded without vendor fallback."""
    return _system_pydantic
