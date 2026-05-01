# Contract Evolution Policy

## Scope

Applies to all transport models in `packages/contracts` used by MCP, worker, and agent boundaries.

## Rules

1. Every public transport payload carries `contract_version`.
2. Backward-incompatible schema changes require a new major version.
3. Backward-compatible additions use minor or patch increments.
4. Replay fixtures must pin and preserve the contract version used at record time.
5. New contract fields must preserve deterministic serialization behavior.

## Compatibility workflow

1. Update model definitions in `packages/contracts`.
2. Update schema export expectations.
3. Add/adjust backward-compatibility tests in `tests/contract`.
4. Update `SOFTWARE-CHECKLIST.md` in the same change.
5. If migration is required, document conversion strategy and supported ranges.

## Current technical note

- `ContractModel` now inherits from `pydantic.BaseModel`.
- Preferred environment is `venv` + installed dependencies.
- A local vendor fallback exists for constrained environments and should be treated as temporary operational support, not the long-term default.
