# SOFTWARE CHECKLIST — Vibe CATIA Platform

Status rule: mark an item complete only when code, tests, docs, and traceability are all updated.  
Primary references: `SOFTWARE-REQUIREMENTS.md`, `SOFTWARE-ARCHITECTURE.md`

---

## Phase 00 — Repository governance and source-of-truth setup
Refs: [REQ 7.1](./SOFTWARE-REQUIREMENTS.md#req-7-1), [REQ 13](./SOFTWARE-REQUIREMENTS.md#req-13), [ARCH 4](./SOFTWARE-ARCHITECTURE.md#arch-4), [ARCH 17](./SOFTWARE-ARCHITECTURE.md#arch-17)

- [x] Create the monorepo root exactly as defined in [ARCH 4](./SOFTWARE-ARCHITECTURE.md#arch-4).
- [x] Add root `README.md` with product overview and repo map.
- [x] Add root `pyproject.toml` with workspace/package management.
- [x] Add `uv.lock` or chosen lockfile strategy.
- [x] Add `.gitignore`, `.env.example`, and environment naming conventions.
- [x] Add `AGENTS.md` at repo root.
- [x] Add `.codex/config.toml`.
- [x] Add `.agents/README.md`.
- [x] Add `.agents/roles/*.toml`.
- [x] Add `.agents/skills/*/SKILL.md`.
- [x] Add doc ownership rules for requirements, architecture, checklist.
- [x] Add traceability rules to CI or repo policy scripts.
- [x] Add semantic versioning policy for contracts and packages.
- [x] Add dependency policy for runtime vs dev-only packages.
- [x] Add contribution guidelines for plugin authors.
- [x] Add naming policy for packages, plugins, tools, fixtures, artifacts.
- [x] Add automated repository structure conformance check script for [ARCH 4](./SOFTWARE-ARCHITECTURE.md#arch-4).

## Phase 01 — Python workspace and engineering standards
Refs: [REQ 10.2](./SOFTWARE-REQUIREMENTS.md#req-10-2), [ARCH 18](./SOFTWARE-ARCHITECTURE.md#arch-18)

- [x] Configure Ruff.
- [x] Configure mypy or pyright.
- [x] Configure pytest and test markers.
- [x] Configure pytest-asyncio.
- [x] Configure coverage thresholds by package.
- [x] Configure pre-commit hooks.
- [x] Configure build backend.
- [x] Add automated tooling configuration consistency check (`scripts/ci/check_python_tooling.py`).
- [x] Configure optional dependency groups for Windows-only packages.
- [x] Provision base dev/CI Python runtime with `python3-venv` + `pip` (or approved equivalent) to avoid fallback-only dependency paths.
- [x] Configure package version source.
- [x] Configure docstring expectations.
- [x] Configure structured logging formatter.
- [x] Configure environment loading pattern.
- [x] Configure CI scripts for Linux-safe validation.
- [x] Configure Windows validation scripts for COM worker packages.
- [x] Add baseline Makefile or task runner commands.

## Phase 02 — Contracts package
Refs: [REQ 7.14](./SOFTWARE-REQUIREMENTS.md#req-7-14), [REQ 9](./SOFTWARE-REQUIREMENTS.md#req-9), [ARCH 5.1](./SOFTWARE-ARCHITECTURE.md#arch-5-1), [ARCH 6](./SOFTWARE-ARCHITECTURE.md#arch-6)

- [x] Create `packages/contracts`.
- [x] Add package metadata and install hooks.
- [x] Define canonical enums for risk class, tool domain, job state, artifact class.
- [x] Define `CapabilityProfile` models.
- [x] Define `WorkerContext` models.
- [x] Define `WorkerOperationRequest` models.
- [x] Define `WorkerOperationResponse` models.
- [x] Define `ToolRequest` / `ToolResponse` envelopes.
- [x] Define `ToolError` model.
- [x] Define `ArtifactRef` model.
- [x] Define `Job` / `JobItem` / `JobSummary` models.
- [x] Define `ApprovalRequest` / `ApprovalDecision` models.
- [x] Define `ReplayFixture` models.
- [x] Define report payload models.
- [x] Define contract version metadata.
- [x] Add JSON schema export helpers.
- [x] Add serialization round-trip tests.
- [x] Migrate bootstrap `ContractModel` to `pydantic.BaseModel` after Python package installer provisioning in dev/CI images.
- [x] Add backward-compatibility tests for contract versions.
- [x] Add docs for contract evolution policy.

## Phase 03 — Domain package
Refs: [REQ 9](./SOFTWARE-REQUIREMENTS.md#req-9), [REQ 10.2](./SOFTWARE-REQUIREMENTS.md#req-10-2), [ARCH 5.2](./SOFTWARE-ARCHITECTURE.md#arch-5-2)

- [x] Create `packages/domain`.
- [x] Define domain entities mirroring canonical contracts.
- [x] Define domain value objects.
- [x] Define domain exceptions.
- [x] Implement invariant validators for artifacts.
- [x] Implement invariant validators for job transitions.
- [x] Implement invariant validators for approvals.
- [x] Implement capability normalization helpers.
- [x] Implement result classification helpers (`unsupported`, `failed`, `not_applicable`).
- [x] Add pure-domain unit tests.
- [x] Add no-I/O enforcement tests or lint rules.

## Phase 04 — Application package and use-case orchestration
Refs: [REQ 7](./SOFTWARE-REQUIREMENTS.md#req-7), [ARCH 5.3](./SOFTWARE-ARCHITECTURE.md#arch-5-3)

- [x] Create `packages/application`.
- [x] Define use-case interface for environment snapshot.
- [x] Define use-case interface for capability refresh.
- [x] Define use-case interface for document open/save/backup/close.
- [x] Define use-case interface for product scan.
- [x] Define use-case interface for part health scan.
- [x] Define use-case interface for export execution.
- [x] Define use-case interface for report generation.
- [x] Define use-case interface for macro execution.
- [x] Define use-case interface for approval-driven mutation.
- [x] Define use-case interface for job orchestration.
- [x] Define application service container wiring.
- [x] Add application-level test doubles.
- [x] Add orchestration tests for success/failure branches.
- [x] Add traceability comments or metadata linking use cases to requirement IDs.

## Phase 05 — Worker protocol and dispatcher
Refs: [REQ 7.3](./SOFTWARE-REQUIREMENTS.md#req-7-3), [REQ 7.15](./SOFTWARE-REQUIREMENTS.md#req-7-15), [ARCH 5.4](./SOFTWARE-ARCHITECTURE.md#arch-5-4), [ARCH 8](./SOFTWARE-ARCHITECTURE.md#arch-8)

- [x] Create `packages/worker_protocol`.
- [x] Define operation registry for worker operations.
- [x] Define operation naming rules.
- [x] Define transport-neutral dispatcher interfaces.
- [x] Define worker client abstraction.
- [x] Define worker adapter lifecycle hooks.
- [x] Define worker timing and warning envelopes.
- [x] Define worker correlation ID propagation.
- [x] Define worker capability refresh handshake.
- [x] Add protocol conformance tests.
- [x] Add operation registry snapshot tests.
- [x] Add docs for adding new worker operations.

## Phase 06 — Artifact store and path policy
Refs: [REQ 7.11](./SOFTWARE-REQUIREMENTS.md#req-7-11), [REQ 9.2](./SOFTWARE-REQUIREMENTS.md#req-9), [ARCH 11](./SOFTWARE-ARCHITECTURE.md#arch-11), [ARCH 14](./SOFTWARE-ARCHITECTURE.md#arch-14)

- [ ] Create `packages/artifact_store`.
- [ ] Implement artifact ID generation.
- [ ] Implement artifact class taxonomy.
- [ ] Implement artifact root configuration.
- [ ] Implement job-scoped artifact directory strategy.
- [ ] Implement provenance metadata writer.
- [ ] Implement artifact lookup APIs.
- [ ] Implement retention metadata support.
- [ ] Implement support-bundle assembly helpers.
- [ ] Add path allowlist enforcement.
- [ ] Add protected-path rejection tests.
- [ ] Add artifact naming tests.
- [ ] Add report/export/backup artifact fixture tests.

## Phase 07 — Policy engine and risk classification
Refs: [REQ 7.12](./SOFTWARE-REQUIREMENTS.md#req-7-12), [REQ 7.17](./SOFTWARE-REQUIREMENTS.md#req-7-17), [REQ 7.18](./SOFTWARE-REQUIREMENTS.md#req-7-18), [ARCH 14](./SOFTWARE-ARCHITECTURE.md#arch-14)

- [ ] Create `packages/policy_engine`.
- [ ] Define risk classes.
- [ ] Define mutation gating rules.
- [ ] Define approval requirement rules.
- [ ] Define path policies for inputs/outputs/backups.
- [ ] Define macro allowlist policy.
- [ ] Define redaction policy for logs/traces.
- [ ] Define capability-aware rejection policy.
- [ ] Add policy decision objects.
- [ ] Add unit tests for every policy branch.
- [ ] Add fixtures for safe-write and guarded-write examples.

## Phase 08 — Capability registry
Refs: [REQ 7.2](./SOFTWARE-REQUIREMENTS.md#req-7-2), [REQ 7.21](./SOFTWARE-REQUIREMENTS.md#req-7-21), [ARCH 5.6](./SOFTWARE-ARCHITECTURE.md#arch-5-6), [ARCH 10](./SOFTWARE-ARCHITECTURE.md#arch-10)

- [ ] Create `packages/capability_registry`.
- [ ] Define raw capability input models.
- [ ] Define normalized capability output models.
- [ ] Create CATIA release mapping tables.
- [ ] Create workbench capability map structure.
- [ ] Create export capability map structure.
- [ ] Create macro capability map structure.
- [ ] Create policy overlay hooks.
- [ ] Add compatibility downgrade helpers.
- [ ] Add unknown-release handling.
- [ ] Add tests for partial capability profiles.
- [ ] Add fixtures for R24 baseline profile.
- [ ] Add fixtures for at least one future release profile.
- [ ] Add docs for extending compatibility matrices.

## Phase 09 — Mock worker
Refs: [REQ 7.15](./SOFTWARE-REQUIREMENTS.md#req-7-15), [ARCH 5.5](./SOFTWARE-ARCHITECTURE.md#arch-5-5), [ARCH 8](./SOFTWARE-ARCHITECTURE.md#arch-8)

- [ ] Create `packages/worker_mock`.
- [ ] Implement protocol-compatible worker entrypoint.
- [ ] Implement mock environment snapshot handler.
- [ ] Implement mock session lifecycle handlers.
- [ ] Implement mock document handlers.
- [ ] Implement mock product scan handlers.
- [ ] Implement mock part scan handlers.
- [ ] Implement mock export handlers.
- [ ] Implement mock macro handlers.
- [ ] Implement mock warnings and error injection.
- [ ] Implement configurable latency simulation.
- [ ] Implement capability-profile selection.
- [ ] Implement deterministic fixture selection by scenario ID.
- [ ] Add conformance tests against worker protocol.
- [ ] Add golden fixtures for happy-path and failure-path runs.

## Phase 10 — Replay worker
Refs: [REQ 7.15](./SOFTWARE-REQUIREMENTS.md#req-7-15), [ARCH 5.5](./SOFTWARE-ARCHITECTURE.md#arch-5-5), [ARCH 15](./SOFTWARE-ARCHITECTURE.md#arch-15)

- [ ] Create `packages/worker_replay`.
- [ ] Implement fixture loader.
- [ ] Implement operation lookup strategy.
- [ ] Implement contract-version compatibility checks for fixtures.
- [ ] Implement strict replay mismatch errors.
- [ ] Implement optional tolerant replay mode for diagnostics.
- [ ] Implement replay timing metadata.
- [ ] Implement artifact replay strategy.
- [ ] Add tests for missing fixture cases.
- [ ] Add tests for contract drift detection.
- [ ] Add documentation for record/replay lifecycle.

## Phase 11 — MCP toolkit and tool registry
Refs: [REQ 7.14](./SOFTWARE-REQUIREMENTS.md#req-7-14), [REQ 8](./SOFTWARE-REQUIREMENTS.md#req-8), [ARCH 5.7](./SOFTWARE-ARCHITECTURE.md#arch-5-7), [ARCH 7](./SOFTWARE-ARCHITECTURE.md#arch-7)

- [ ] Create `packages/mcp_toolkit`.
- [ ] Implement base tool metadata model.
- [ ] Implement tool registration API.
- [ ] Implement tool version registration.
- [ ] Implement schema export pipeline.
- [ ] Implement dry-run helper utilities.
- [ ] Implement structured error presenter helpers.
- [ ] Implement artifact attachment helper.
- [ ] Implement capability gate helper.
- [ ] Implement policy gate helper.
- [ ] Add tests for duplicate tool names.
- [ ] Add tests for missing metadata.
- [ ] Add tests for version conflicts.
- [ ] Add docs for authoring new tools.

## Phase 12 — Job runtime
Refs: [REQ 7.10](./SOFTWARE-REQUIREMENTS.md#req-7-10), [ARCH 5.8](./SOFTWARE-ARCHITECTURE.md#arch-5-8), [ARCH 11](./SOFTWARE-ARCHITECTURE.md#arch-11)

- [ ] Create `packages/job_runtime`.
- [ ] Implement job state machine.
- [ ] Implement item-level state tracking.
- [ ] Implement queue interfaces.
- [ ] Implement retry policy.
- [ ] Implement cancellation hooks.
- [ ] Implement approval wait state.
- [ ] Implement resume semantics.
- [ ] Implement batch manifest parsing.
- [ ] Implement dry-run batch support.
- [ ] Implement summary aggregation.
- [ ] Add state transition tests.
- [ ] Add multi-item partial success tests.
- [ ] Add cancellation/resume tests.

## Phase 13 — Observability package
Refs: [REQ 7.19](./SOFTWARE-REQUIREMENTS.md#req-7-19), [REQ 10.6](./SOFTWARE-REQUIREMENTS.md#req-10-6), [ARCH 13](./SOFTWARE-ARCHITECTURE.md#arch-13)

- [ ] Create `packages/observability`.
- [ ] Define structured log schema.
- [ ] Implement correlation ID helpers.
- [ ] Implement per-job log context.
- [ ] Implement worker operation logging adapters.
- [ ] Implement MCP request logging adapters.
- [ ] Implement LangSmith trace helpers.
- [ ] Implement redaction-aware logging filters.
- [ ] Implement metrics emission hooks.
- [ ] Implement support bundle assembly.
- [ ] Add tests for log schema validity.
- [ ] Add tests for redaction.
- [ ] Add docs for trace correlation.

## Phase 14 — MCP server application
Refs: [REQ 7.14](./SOFTWARE-REQUIREMENTS.md#req-7-14), [ARCH 7](./SOFTWARE-ARCHITECTURE.md#arch-7)

- [ ] Create `apps/mcp_server`.
- [ ] Implement configuration loading.
- [ ] Implement dependency injection.
- [ ] Implement server bootstrap.
- [ ] Implement middleware for correlation IDs.
- [ ] Implement middleware for schema validation.
- [ ] Implement middleware for policy enforcement.
- [ ] Implement middleware for artifact enrichment.
- [ ] Implement `environment.*` tools.
- [ ] Implement `session.*` tools.
- [ ] Implement `document.*` tools.
- [ ] Implement `product.*` tools.
- [ ] Implement `part.*` tools.
- [ ] Implement `drawing.*` tools.
- [ ] Implement `measurement.*` tools.
- [ ] Implement `export.*` tools.
- [ ] Implement `job.*` tools.
- [ ] Implement `report.*` tools.
- [ ] Implement `macro.*` tools.
- [ ] Implement `approval.*` tools.
- [ ] Implement `admin.*` tools.
- [ ] Add tool-list snapshot tests.
- [ ] Add end-to-end MCP tests against mock worker.
- [ ] Add docs for MCP startup and health checks.

## Phase 15 — Core CATIA plugins
Refs: [REQ 7.4](./SOFTWARE-REQUIREMENTS.md#req-7-4), [REQ 7.5](./SOFTWARE-REQUIREMENTS.md#req-7-5), [REQ 7.6](./SOFTWARE-REQUIREMENTS.md#req-7-6), [REQ 7.7](./SOFTWARE-REQUIREMENTS.md#req-7-7), [REQ 7.8](./SOFTWARE-REQUIREMENTS.md#req-7-8), [REQ 7.9](./SOFTWARE-REQUIREMENTS.md#req-7-9), [ARCH 9](./SOFTWARE-ARCHITECTURE.md#arch-9)

- [ ] Create `plugins/catia_core`.
- [ ] Register environment, session, and document capabilities.
- [ ] Create `plugins/catia_product`.
- [ ] Register product structure scans.
- [ ] Register broken-link diagnostics.
- [ ] Create `plugins/catia_part`.
- [ ] Register part health scan operations.
- [ ] Register parameter operations.
- [ ] Register relations/formulas inspection.
- [ ] Create `plugins/catia_drafting`.
- [ ] Register drawing inspection operations.
- [ ] Register drawing export operations.
- [ ] Create `plugins/catia_measurement`.
- [ ] Register measurement operations.
- [ ] Create `plugins/catia_export`.
- [ ] Register export profile operations.
- [ ] Add plugin-specific capability rules.
- [ ] Add plugin-specific policy hints.
- [ ] Add plugin-specific mock fixtures.
- [ ] Add plugin-specific contract tests.
- [ ] Add plugin author docs.

## Phase 16 — Standards and QA plugin
Refs: [REQ 7.11](./SOFTWARE-REQUIREMENTS.md#req-7-11), [REQ 7.12](./SOFTWARE-REQUIREMENTS.md#req-7-12), [ARCH 9](./SOFTWARE-ARCHITECTURE.md#arch-9)

- [ ] Create `plugins/standards_qa`.
- [ ] Define rule model for standards checks.
- [ ] Define metadata compliance checks.
- [ ] Define naming convention checks.
- [ ] Define parameter presence checks.
- [ ] Define export readiness checks.
- [ ] Implement standards report generation.
- [ ] Implement safe auto-fix hooks for low-risk metadata corrections.
- [ ] Add dry-run standards remediation flow.
- [ ] Add tests for rules and reports.
- [ ] Add fixtures for pass/fail cases.

## Phase 17 — Macro bridge plugin and registry
Refs: [REQ 7.13](./SOFTWARE-REQUIREMENTS.md#req-7-13), [ARCH 8.5](./SOFTWARE-ARCHITECTURE.md#arch-8)

- [ ] Create `packages/worker_macros`.
- [ ] Define macro metadata schema.
- [ ] Define macro input/output schema wrappers.
- [ ] Define macro approval class rules.
- [ ] Implement macro registry loader.
- [ ] Implement macro path policy.
- [ ] Implement macro invocation adapter.
- [ ] Implement macro result capture.
- [ ] Implement macro artifact capture.
- [ ] Create `plugins/catia_macro_bridge`.
- [ ] Register macro discovery tool(s).
- [ ] Register macro execute tool(s).
- [ ] Add mock macro fixtures.
- [ ] Add policy tests for unknown or blocked macros.
- [ ] Add operator docs for macro onboarding.

## Phase 18 — Operator CLI
Refs: [REQ 6](./SOFTWARE-REQUIREMENTS.md#req-6), [REQ 7.10](./SOFTWARE-REQUIREMENTS.md#req-7-10), [ARCH 4](./SOFTWARE-ARCHITECTURE.md#arch-4)

- [ ] Create `apps/operator_cli`.
- [ ] Add command for environment snapshot.
- [ ] Add command for capability dump.
- [ ] Add command for batch manifest validation.
- [ ] Add command for replay execution.
- [ ] Add command for artifact lookup.
- [ ] Add command for approval decisions.
- [ ] Add command for support bundle export.
- [ ] Add CLI tests.
- [ ] Add help text and examples.

## Phase 19 — LangGraph state, memory, and orchestration
Refs: [REQ 7.16](./SOFTWARE-REQUIREMENTS.md#req-7-16), [REQ 7.17](./SOFTWARE-REQUIREMENTS.md#req-7-17), [ARCH 12](./SOFTWARE-ARCHITECTURE.md#arch-12)

- [ ] Create `packages/agent_graph`.
- [ ] Define top-level graph state schema.
- [ ] Define planner input/output schema.
- [ ] Define inspection summary schema.
- [ ] Define proposal schema.
- [ ] Define approval request schema.
- [ ] Define execution result schema.
- [ ] Define verification schema.
- [ ] Implement graph nodes for intake, capability check, planning, inspection, proposal, approval gate, execution, verification, reporting.
- [ ] Implement subgraph for export workflows.
- [ ] Implement subgraph for standards/QA sweeps.
- [ ] Implement subgraph for guarded mutation workflows.
- [ ] Create `packages/agent_memory`.
- [ ] Implement checkpointer backend abstraction.
- [ ] Implement thread ID policy.
- [ ] Implement resumability hooks.
- [ ] Add graph tests for every branch.
- [ ] Add replay-backed graph tests.
- [ ] Add approval gate tests.

## Phase 20 — LangChain integration
Refs: [REQ 7.16](./SOFTWARE-REQUIREMENTS.md#req-7-16), [ARCH 12.1](./SOFTWARE-ARCHITECTURE.md#arch-12)

- [ ] Define model factory abstraction.
- [ ] Define tool adapter layer from MCP to LangChain tools.
- [ ] Define prompt template strategy per role.
- [ ] Implement planner agent wrapper.
- [ ] Implement inspector agent wrapper.
- [ ] Implement verifier agent wrapper.
- [ ] Implement approval coordinator wrapper.
- [ ] Implement report synthesizer wrapper.
- [ ] Add structured output parsing.
- [ ] Add tool constraint middleware.
- [ ] Add tests for prompt + schema alignment.
- [ ] Add tests for tool-call guardrails.

## Phase 21 — LangSmith tracing and evaluation
Refs: [REQ 7.19](./SOFTWARE-REQUIREMENTS.md#req-7-19), [ARCH 13](./SOFTWARE-ARCHITECTURE.md#arch-13)

- [ ] Create `packages/agent_eval`.
- [ ] Configure LangSmith tracing.
- [ ] Link MCP tool calls into trace spans.
- [ ] Link worker operations into trace spans.
- [ ] Add dataset format for agent scenarios.
- [ ] Add eval for planning quality.
- [ ] Add eval for tool selection correctness.
- [ ] Add eval for approval correctness.
- [ ] Add eval for report quality.
- [ ] Add eval for replay consistency.
- [ ] Add redaction tests for traces.
- [ ] Add CI job for evaluation smoke suite.

## Phase 22 — COM worker foundations (Windows)
Refs: [REQ 7.3](./SOFTWARE-REQUIREMENTS.md#req-7-3), [REQ 7.4](./SOFTWARE-REQUIREMENTS.md#req-7-4), [ARCH 8.3](./SOFTWARE-ARCHITECTURE.md#arch-8)

- [ ] Create `packages/worker_com`.
- [ ] Add platform guards for Windows-only imports.
- [ ] Add pywin32 dependency group.
- [ ] Implement worker bootstrap.
- [ ] Implement dedicated COM/STA automation thread.
- [ ] Implement command queue.
- [ ] Implement session attach/start logic.
- [ ] Implement session health probe.
- [ ] Implement CATIA application handle management.
- [ ] Implement graceful shutdown.
- [ ] Implement timeout handling.
- [ ] Implement cancellation signaling.
- [ ] Implement crash recovery envelope.
- [ ] Add Windows-only unit/integration harness.
- [ ] Add COM worker protocol conformance suite.

## Phase 23 — COM worker: environment and session operations
Refs: [REQ 7.2](./SOFTWARE-REQUIREMENTS.md#req-7-2), [REQ 7.3](./SOFTWARE-REQUIREMENTS.md#req-7-3), [ARCH 8](./SOFTWARE-ARCHITECTURE.md#arch-8)

- [ ] Implement real environment snapshot operation.
- [ ] Implement CATIA release discovery.
- [ ] Implement raw workbench/license discovery hooks.
- [ ] Implement worker capability response.
- [ ] Implement session status operation.
- [ ] Implement startup diagnostics artifact.
- [ ] Implement failure diagnostics artifact.
- [ ] Add replay recordings for environment/session operations.
- [ ] Add Windows validation docs.

## Phase 24 — COM worker: document operations
Refs: [REQ 7.4](./SOFTWARE-REQUIREMENTS.md#req-7-4), [ARCH 8](./SOFTWARE-ARCHITECTURE.md#arch-8)

- [ ] Implement document open.
- [ ] Implement document create.
- [ ] Implement document save.
- [ ] Implement document save-as.
- [ ] Implement document close.
- [ ] Implement document info inspection.
- [ ] Implement document backup helper integration.
- [ ] Implement missing-path and locked-file handling.
- [ ] Add replay recordings for document flows.
- [ ] Add contract tests for document operations.

## Phase 25 — COM worker: product structure operations
Refs: [REQ 7.5](./SOFTWARE-REQUIREMENTS.md#req-7-5), [ARCH 9](./SOFTWARE-ARCHITECTURE.md#arch-9)

- [ ] Implement product tree traversal.
- [ ] Implement instance/reference extraction.
- [ ] Implement dependency graph extraction.
- [ ] Implement broken-link detection.
- [ ] Implement filtered-depth traversal.
- [ ] Implement product report payload builder.
- [ ] Add replay recordings for healthy and broken assemblies.
- [ ] Add contract tests for product scan outputs.

## Phase 26 — COM worker: part and parameter operations
Refs: [REQ 7.6](./SOFTWARE-REQUIREMENTS.md#req-7-6), [ARCH 9](./SOFTWARE-ARCHITECTURE.md#arch-9)

- [ ] Implement part structure inspection.
- [ ] Implement body and hybrid body enumeration.
- [ ] Implement parameter read.
- [ ] Implement parameter write with units validation.
- [ ] Implement relation/formula inspection.
- [ ] Implement part health scan.
- [ ] Implement update/status capture.
- [ ] Implement safe write result capture.
- [ ] Add replay recordings for part scans.
- [ ] Add replay recordings for parameter writes.
- [ ] Add contract tests for read/write parity.

## Phase 27 — COM worker: drawing, measurement, export
Refs: [REQ 7.7](./SOFTWARE-REQUIREMENTS.md#req-7-7), [REQ 7.8](./SOFTWARE-REQUIREMENTS.md#req-7-8), [REQ 7.9](./SOFTWARE-REQUIREMENTS.md#req-7-9)

- [ ] Implement drawing metadata inspection.
- [ ] Implement drawing export handlers.
- [ ] Implement measurement/mass-property handlers.
- [ ] Implement export profile resolution.
- [ ] Implement export result capture.
- [ ] Implement not-available vs failed result classification.
- [ ] Add replay recordings for exports.
- [ ] Add replay recordings for measurements.
- [ ] Add contract tests for output artifacts.

## Phase 28 — Approval and guarded mutation flows
Refs: [REQ 7.12](./SOFTWARE-REQUIREMENTS.md#req-7-12), [REQ 7.17](./SOFTWARE-REQUIREMENTS.md#req-7-17), [ARCH 11](./SOFTWARE-ARCHITECTURE.md#arch-11)

- [ ] Implement approval request persistence.
- [ ] Implement approval decision ingestion.
- [ ] Implement pre-mutation backup enforcement.
- [ ] Implement dry-run mutation plans.
- [ ] Implement guarded execution branch.
- [ ] Implement rejected approval branch.
- [ ] Implement rollback-to-backup flow.
- [ ] Add integration tests for approval gating.
- [ ] Add integration tests for rollback.

## Phase 29 — Batch orchestration and manifests
Refs: [REQ 7.10](./SOFTWARE-REQUIREMENTS.md#req-7-10), [ARCH 11](./SOFTWARE-ARCHITECTURE.md#arch-11)

- [ ] Define batch manifest schema.
- [ ] Implement batch manifest validation.
- [ ] Implement folder expansion strategy.
- [ ] Implement item-level artifact partitioning.
- [ ] Implement batch summary aggregation.
- [ ] Implement resume-from-item support.
- [ ] Implement partial retry support.
- [ ] Add tests for large manifest handling.
- [ ] Add operator docs for batch runs.

## Phase 30 — Report generation
Refs: [REQ 7.11](./SOFTWARE-REQUIREMENTS.md#req-7-11), [ARCH 11](./SOFTWARE-ARCHITECTURE.md#arch-11)

- [ ] Implement JSON result normalizer.
- [ ] Implement Markdown report templates.
- [ ] Implement HTML report templates.
- [ ] Implement report provenance section.
- [ ] Implement before/after diff section.
- [ ] Implement capability snapshot section.
- [ ] Implement approval history section.
- [ ] Implement report artifact registration.
- [ ] Add tests for report completeness.
- [ ] Add fixtures for each major report type.

## Phase 31 — Agent service application
Refs: [REQ 7.16](./SOFTWARE-REQUIREMENTS.md#req-7-16), [ARCH 12](./SOFTWARE-ARCHITECTURE.md#arch-12)

- [ ] Create `apps/agent_service`.
- [ ] Implement service configuration.
- [ ] Implement graph bootstrap.
- [ ] Implement model provider wiring.
- [ ] Implement MCP client wiring to local server.
- [ ] Implement worker-mode selection (`mock`, `replay`, `com`).
- [ ] Implement approval callback interface.
- [ ] Implement report return interface.
- [ ] Add service health checks.
- [ ] Add integration tests for read-only flows.
- [ ] Add integration tests for guarded-write flows.

## Phase 32 — Codex repo optimization
Refs: [REQ 7.1](./SOFTWARE-REQUIREMENTS.md#req-7-1), [ARCH 17](./SOFTWARE-ARCHITECTURE.md#arch-17)

- [x] Finalize concise root `AGENTS.md`.
- [x] Validate `.codex/config.toml` against current Codex config expectations.
- [x] Validate `.agents/roles/*.toml` load paths.
- [x] Validate `.agents/skills/*/SKILL.md` metadata format.
- [x] Add skill descriptions with narrow triggers.
- [x] Add repo instructions to always consult requirements + architecture + checklist.
- [x] Add guidance for updating traceability after code changes.
- [x] Add guidance for when to use each specialist skill.
- [x] Add docs for Codex operators on how to run trusted project config.
- [x] Add smoke prompts to test each skill/role.
- [x] Add local structural validator for Codex assets (`scripts/dev/validate_codex_assets.py`).

## Phase 33 — CI/CD and validation matrix
Refs: [REQ 10](./SOFTWARE-REQUIREMENTS.md#req-10), [ARCH 15](./SOFTWARE-ARCHITECTURE.md#arch-15), [ARCH 16](./SOFTWARE-ARCHITECTURE.md#arch-16)

- [ ] Create Linux CI workflow.
- [ ] Add lint/type/test stages.
- [ ] Add mock/replay integration stage.
- [ ] Add agent test stage.
- [ ] Add evaluation smoke stage.
- [ ] Create Windows validation workflow or runbook.
- [ ] Add COM worker protocol conformance stage.
- [ ] Add release artifact packaging stage.
- [ ] Add docs publishing stage.
- [ ] Add traceability consistency stage.

## Phase 34 — Security hardening
Refs: [REQ 7.18](./SOFTWARE-REQUIREMENTS.md#req-7-18), [REQ 10.4](./SOFTWARE-REQUIREMENTS.md#req-10-4), [ARCH 14](./SOFTWARE-ARCHITECTURE.md#arch-14)

- [ ] Audit secret handling.
- [ ] Audit path policy enforcement.
- [ ] Audit macro allowlist enforcement.
- [ ] Audit guarded-write approval enforcement.
- [ ] Audit unsupported-operation rejection paths.
- [ ] Audit trace redaction paths.
- [ ] Add security regression tests.
- [ ] Add operator security runbook.

## Phase 35 — Developer and operator documentation
Refs: [REQ 12](./SOFTWARE-REQUIREMENTS.md#req-12), [ARCH 4](./SOFTWARE-ARCHITECTURE.md#arch-4)

- [ ] Write developer setup guide for Linux mock mode.
- [ ] Write developer setup guide for Windows COM mode.
- [ ] Write plugin authoring guide.
- [ ] Write macro onboarding guide.
- [ ] Write operator runbook for diagnostics.
- [ ] Write operator runbook for guarded mutation.
- [ ] Write artifact and replay fixture guide.
- [ ] Write incident/support bundle guide.
- [ ] Write release qualification guide.

## Phase 36 — Qualification and release readiness
Refs: [REQ 11](./SOFTWARE-REQUIREMENTS.md#req-11), [ARCH 19](./SOFTWARE-ARCHITECTURE.md#arch-19)

- [ ] Run full traceability audit.
- [ ] Run contract compatibility audit.
- [ ] Run mock/replay parity audit.
- [ ] Run guarded-write approval audit.
- [ ] Run replay-backed agent regression suite.
- [ ] Run Windows qualification plan.
- [ ] Freeze initial compatibility matrix.
- [ ] Tag release candidates.
- [ ] Produce release notes.
- [ ] Produce initial operator handoff package.

## Ongoing discipline — apply to every future change
Refs: [REQ 13](./SOFTWARE-REQUIREMENTS.md#req-13), [ARCH 19](./SOFTWARE-ARCHITECTURE.md#arch-19)

- [ ] Link each feature branch to requirement IDs.
- [ ] Update architecture when module boundaries change.
- [ ] Update checklist when new workstreams appear.
- [ ] Add or update fixtures when behavior changes.
- [ ] Add replay data when COM behavior becomes known.
- [ ] Add LangSmith evals for new agent behaviors.
- [ ] Validate Codex skills and instructions after repo changes.
- [ ] Refuse undocumented shortcuts.
