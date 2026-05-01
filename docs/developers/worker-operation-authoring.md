# Worker Operation Authoring

This guide defines how to add a new worker operation without breaking protocol
contracts.

## 1. Operation naming rule

- Use dotted lower-snake format: `domain.action_name`.
- Valid examples: `session.ping`, `product.scan_structure`.
- Invalid examples: `Session.Ping`, `session`, `session-ping`.
- Naming validation lives in
  `packages/worker_protocol/src/vibe_catia_worker_protocol/operation_names.py`.

## 2. Register operation spec

1. Add a `WorkerOperationSpec` in
   `packages/worker_protocol/src/vibe_catia_worker_protocol/registry.py`.
2. Set:
   - `requires_session`
   - `mutates_state`
   - `supports_dry_run`
   - `capability_tags`
3. Keep description explicit and stable.

## 3. Implement handler in worker backend

- Register handler in dispatcher with the same operation name.
- Handler must return `WorkerOperationResultEnvelope` with:
  - matching `operation`,
  - matching `correlation_id`,
  - `error` populated when `ok=false`,
  - optional `timing` and `warnings`.

## 4. Capability refresh compatibility

- When operation impacts capability availability, ensure worker refresh path
  supports `capability.refresh`.
- Use `perform_capability_refresh_handshake` and preserve correlation IDs.

## 5. Required tests

- Add/adjust protocol conformance tests in `tests/unit/test_phase05_*`.
- Update registry snapshot fixture at
  `tests/unit/fixtures/phase05_worker_operation_registry_snapshot.json`.
- Verify:
  - naming validation,
  - duplicate protection,
  - unknown operation rejection,
  - correlation propagation.
