"""Backward-compatibility tests for contract version utilities."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
CONTRACTS_SRC = ROOT / "packages" / "contracts" / "src"

if str(CONTRACTS_SRC) not in sys.path:
    sys.path.insert(0, str(CONTRACTS_SRC))

from vibe_catia_contracts import (  # noqa: E402
    CONTRACT_VERSION,
    ContractVersionMetadata,
    is_backward_compatible_with_current,
    is_contract_version_supported,
    parse_semver,
)


class ContractVersionCompatibilityTests(unittest.TestCase):
    def test_parse_semver(self) -> None:
        self.assertEqual(parse_semver("1.2.3"), (1, 2, 3))

    def test_supported_range_inclusive(self) -> None:
        self.assertTrue(
            is_contract_version_supported("1.0.0", min_supported="1.0.0", max_supported="1.2.0")
        )
        self.assertTrue(
            is_contract_version_supported("1.2.0", min_supported="1.0.0", max_supported="1.2.0")
        )
        self.assertFalse(
            is_contract_version_supported("1.3.0", min_supported="1.0.0", max_supported="1.2.0")
        )

    def test_backward_compatibility_same_major(self) -> None:
        self.assertTrue(is_backward_compatible_with_current("1.0.0", current="1.2.0"))
        self.assertTrue(is_backward_compatible_with_current("1.1.5", current="1.2.0"))
        self.assertFalse(is_backward_compatible_with_current("2.0.0", current="1.2.0"))
        self.assertFalse(is_backward_compatible_with_current("1.3.0", current="1.2.0"))

    def test_contract_metadata_defaults(self) -> None:
        metadata = ContractVersionMetadata()
        self.assertEqual(metadata.contract_version, CONTRACT_VERSION)
        self.assertEqual(metadata.min_supported_version, CONTRACT_VERSION)
        self.assertEqual(metadata.max_supported_version, CONTRACT_VERSION)


if __name__ == "__main__":
    unittest.main()
