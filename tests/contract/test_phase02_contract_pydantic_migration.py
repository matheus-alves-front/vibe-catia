"""Migration checks for ContractModel -> pydantic.BaseModel."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS_SRC = ROOT / "packages" / "contracts" / "src"

if str(CONTRACTS_SRC) not in sys.path:
    sys.path.insert(0, str(CONTRACTS_SRC))

from vibe_catia_contracts import ContractModel, ToolRequest, using_system_pydantic  # noqa: E402
from vibe_catia_contracts.enums import RiskClass, ToolDomain  # noqa: E402
from pydantic import BaseModel  # type: ignore  # noqa: E402


class ContractPydanticMigrationTests(unittest.TestCase):
    def test_contract_model_inherits_pydantic_base_model(self) -> None:
        self.assertTrue(issubclass(ContractModel, BaseModel))

    def test_model_validate_and_dump_compatibility(self) -> None:
        req = ToolRequest.model_validate(
            {
                "tool_name": "environment.snapshot",
                "tool_version": "1.0.0",
                "tool_domain": ToolDomain.ENVIRONMENT,
                "risk_class": RiskClass.READ_ONLY,
                "correlation_id": "corr-1",
                "requested_at": "2026-03-05T00:00:00+00:00",
                "dry_run": True,
                "payload": {"scope": "full"},
            }
        )

        payload = req.model_dump()
        self.assertEqual(payload["tool_name"], "environment.snapshot")
        self.assertEqual(payload["risk_class"], "read_only")
        self.assertEqual(payload["correlation_id"], "corr-1")

    def test_runtime_reports_pydantic_source(self) -> None:
        self.assertIn(using_system_pydantic(), {True, False})


if __name__ == "__main__":
    unittest.main()
