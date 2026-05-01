# vibe-catia-contracts

Canonical typed contracts for MCP, worker, and agent boundaries.

Scope (Phase 02 slice):

- enums for risk/domain/state/artifact classes,
- capability, worker, and tool envelopes,
- job, approval, replay fixture, and report payload contracts,
- version metadata,
- schema export helpers,
- serialization round-trip tests.

The package is intentionally transport-focused and avoids filesystem/COM/runtime coupling.

Current bootstrap note:

- `ContractModel` now inherits from `pydantic.BaseModel`.
- Preferred runtime is a standard Python environment with `venv` + installed dependencies.
- When `pydantic` is unavailable, the package supports a local vendor fallback path (`.vendor/pydantic_deb/extracted/...`) for constrained environments.
