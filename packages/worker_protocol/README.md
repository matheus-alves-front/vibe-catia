# vibe-catia-worker-protocol

Transport-neutral worker protocol contracts and dispatcher abstractions.

Scope (Phase 05):

- operation registry and naming rules,
- worker operation request/result envelopes,
- dispatcher and client abstractions,
- adapter lifecycle hooks,
- correlation ID propagation,
- capability refresh handshake models,
- protocol conformance and registry snapshot tests.

Non-goals:

- no COM implementation details,
- no MCP server coupling,
- no filesystem/network side effects.
