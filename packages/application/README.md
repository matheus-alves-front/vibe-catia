# vibe-catia-application

Application-layer use case interfaces and orchestration for Vibe CATIA Platform.

Scope (Phase 04 slice):

- typed use case commands/results and execution context,
- use case interfaces for environment, capabilities, documents, product, part, export,
  report, macro, approval, and job flows,
- service-container wiring for interface binding,
- orchestration wrapper for success/failure handling,
- application test doubles for deterministic unit testing.

Traceability:

- use case requirement mappings live in
  `src/vibe_catia_application/use_cases.py` (`USE_CASE_TRACEABILITY`).
