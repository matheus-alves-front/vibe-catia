# SOFTWARE ARCHITECTURE — Vibe CATIA Platform

Version: 1.0  
Status: Baseline architecture  
Companion documents: `SOFTWARE-REQUIREMENTS.md`, `SOFTWARE-CHECKLIST.md`

---

<a id="arch-1"></a>
## 1. Architecture objectives

This architecture is designed to satisfy the complete-product requirements in `SOFTWARE-REQUIREMENTS.md` without introducing hidden technical debt.

Primary objectives:

- isolate Windows-only CATIA automation from the rest of the system,
- keep the MCP layer stable while CATIA plugins evolve,
- let Linux development proceed without COM,
- give the LangGraph agent a deterministic, typed execution surface,
- make Codex productive in the repository through strong instruction layering and subagent specialization,
- support long-term maintenance across CATIA releases and client-specific extensions.

<a id="arch-2"></a>
## 2. Architecture style

### 2.1 Chosen style

The system uses a **modular monorepo** with a **ports-and-adapters / clean architecture** core:

- **Domain layer**: business concepts and typed contracts.
- **Application layer**: use cases, orchestration, policy, approval, and artifact logic.
- **Interface layer**: MCP server, HTTP APIs, CLI commands, agent entrypoints.
- **Infrastructure layer**: COM worker, filesystem, storage, logging, replay, LangSmith, service wrappers.
- **Extension layer**: CATIA plugins, macro packs, client adapters, Codex skills.

### 2.2 Why this style

This style prevents the most damaging failure mode of a CATIA automation project: COM details leaking into every part of the codebase.  
It also keeps the LangGraph agent from becoming a second undocumented control plane.

<a id="arch-3"></a>
## 3. Runtime topology

```text
+---------------------------+        +----------------------------------+
| Codex / IDE / Developers  |        | External MCP clients / Operators |
+-------------+-------------+        +----------------+-----------------+
              |                                       |
              v                                       v
        +-----+---------------------------------------+------+
        |                MCP Server (Python)                 |
        | tool registry | schema validation | policies       |
        | artifacts     | job orchestration | auth hooks     |
        +----------------------+-----------------------------+
                               |
                               v
                 +-------------+--------------+
                 | Worker Client / Dispatcher |
                 +-------------+--------------+
                               |
            +------------------+------------------+
            |                                     |
            v                                     v
+-----------+------------+            +-----------+------------+
| Mock / Replay Worker   |            | Windows COM Worker     |
| Linux-safe             |            | pywin32 + CATIA COM    |
| fixtures + recordings  |            | STA queue + macro host |
+-----------+------------+            +-----------+------------+
            |                                     |
            v                                     v
  +---------+---------+               +-----------+-----------+
  | Replay fixtures   |               | CATIA V5 + filesystem |
  +-------------------+               +-----------------------+

                               ^
                               |
                  +------------+-------------+
                  | LangGraph Agent Runtime |
                  | planner | verifier | HITL|
                  +------------+-------------+
                               |
                               v
                        +------+------+
                        | LangSmith   |
                        | traces/eval |
                        +-------------+
```

<a id="arch-4"></a>
## 4. Core repository structure

```text
vibe-catia/
├── AGENTS.md
├── SOFTWARE-REQUIREMENTS.md
├── SOFTWARE-ARCHITECTURE.md
├── SOFTWARE-CHECKLIST.md
├── README.md
├── pyproject.toml
├── uv.lock
├── .gitignore
├── .env.example
├── .codex/
│   └── config.toml
├── .agents/
│   ├── README.md
│   ├── roles/
│   │   ├── planner.toml
│   │   ├── catia-architect.toml
│   │   ├── mcp-toolsmith.toml
│   │   ├── com-worker.toml
│   │   ├── langgraph-engineer.toml
│   │   └── qa-auditor.toml
│   └── skills/
│       ├── requirements-guardian/
│       │   └── SKILL.md
│       ├── architecture-guardian/
│       │   └── SKILL.md
│       ├── mcp-toolsmith/
│       │   └── SKILL.md
│       ├── windows-com-worker/
│       │   └── SKILL.md
│       ├── mock-replay-engineer/
│       │   └── SKILL.md
│       ├── catia-domain-architect/
│       │   └── SKILL.md
│       ├── langgraph-orchestrator/
│       │   └── SKILL.md
│       ├── langsmith-evaluator/
│       │   └── SKILL.md
│       └── quality-hardener/
│           └── SKILL.md
├── apps/
│   ├── mcp_server/
│   │   ├── pyproject.toml
│   │   └── src/vibe_catia_mcp_server/
│   ├── agent_service/
│   │   ├── pyproject.toml
│   │   └── src/vibe_catia_agent_service/
│   └── operator_cli/
│       ├── pyproject.toml
│       └── src/vibe_catia_operator_cli/
├── packages/
│   ├── contracts/
│   │   └── src/vibe_catia_contracts/
│   ├── domain/
│   │   └── src/vibe_catia_domain/
│   ├── application/
│   │   └── src/vibe_catia_application/
│   ├── plugin_sdk/
│   │   └── src/vibe_catia_plugin_sdk/
│   ├── mcp_toolkit/
│   │   └── src/vibe_catia_mcp_toolkit/
│   ├── worker_protocol/
│   │   └── src/vibe_catia_worker_protocol/
│   ├── worker_mock/
│   │   └── src/vibe_catia_worker_mock/
│   ├── worker_replay/
│   │   └── src/vibe_catia_worker_replay/
│   ├── worker_com/
│   │   └── src/vibe_catia_worker_com/
│   ├── worker_macros/
│   │   └── src/vibe_catia_worker_macros/
│   ├── capability_registry/
│   │   └── src/vibe_catia_capability_registry/
│   ├── artifact_store/
│   │   └── src/vibe_catia_artifact_store/
│   ├── job_runtime/
│   │   └── src/vibe_catia_job_runtime/
│   ├── policy_engine/
│   │   └── src/vibe_catia_policy_engine/
│   ├── agent_graph/
│   │   └── src/vibe_catia_agent_graph/
│   ├── agent_memory/
│   │   └── src/vibe_catia_agent_memory/
│   ├── agent_eval/
│   │   └── src/vibe_catia_agent_eval/
│   ├── observability/
│   │   └── src/vibe_catia_observability/
│   └── testing_support/
│       └── src/vibe_catia_testing_support/
├── plugins/
│   ├── catia_core/
│   ├── catia_product/
│   ├── catia_part/
│   ├── catia_drafting/
│   ├── catia_measurement/
│   ├── catia_export/
│   ├── catia_macro_bridge/
│   ├── standards_qa/
│   └── client_overrides/
├── fixtures/
│   ├── mock/
│   ├── replay/
│   ├── capability_profiles/
│   └── evals/
├── scripts/
│   ├── dev/
│   ├── ci/
│   ├── release/
│   └── windows/
├── tests/
│   ├── unit/
│   ├── contract/
│   ├── integration/
│   ├── replay/
│   ├── agent/
│   └── e2e/
└── docs/
    ├── operators/
    ├── developers/
    ├── plugins/
    ├── policies/
    └── runbooks/
```

<a id="arch-5"></a>
## 5. Package responsibilities

<a id="arch-5-1"></a>
### 5.1 `packages/contracts`

Owns all public data models and schemas.

Contains:

- Pydantic models for requests, responses, errors, artifacts, jobs, approvals, and capabilities.
- JSON schema export helpers.
- Canonical enums and versioning helpers.
- Stable tool metadata models.

Rules:

- No filesystem calls.
- No COM imports.
- No LangGraph imports.
- Backward compatibility policy enforced here first.

<a id="arch-5-2"></a>
### 5.2 `packages/domain`

Owns business entities and invariants.

Contains:

- core entities (`CapabilityProfile`, `Artifact`, `Job`, `ApprovalRequest`, etc.),
- value objects,
- domain-specific error types,
- invariant validation that is not transport-specific.

Rules:

- No I/O.
- No framework code.
- Pure domain semantics only.

<a id="arch-5-3"></a>
### 5.3 `packages/application`

Owns use cases and orchestration that are independent of interface.

Contains:

- use-case services (`ScanProductStructure`, `ExportDocument`, `RunGuardedMutation`, `GenerateHealthReport`),
- policy application,
- approval branching,
- artifact registration orchestration,
- worker dispatch abstractions.

Rules:

- talks to interfaces/ports, never to concrete COM or filesystem adapters directly.

<a id="arch-5-4"></a>
### 5.4 `packages/worker_protocol`

Owns the internal contract between the MCP layer/agent layer and any worker implementation.

Contains:

- operation envelopes,
- worker request/response models,
- transport-neutral operation names,
- capability exchange models,
- worker error semantics.

This is the most important isolation seam in the system.

<a id="arch-5-5"></a>
### 5.5 `packages/worker_mock`, `packages/worker_replay`, `packages/worker_com`

These are mutually swappable worker backends.

- `worker_mock`: synthetic behavior for local development.
- `worker_replay`: deterministic playback from recorded sessions.
- `worker_com`: real Windows implementation using pywin32 and COM.

Rule: all three must implement the same protocol and contract tests.

<a id="arch-5-6"></a>
### 5.6 `packages/capability_registry`

Owns:

- normalized CATIA release matrix,
- plugin capability maps,
- workbench flags,
- export support matrix,
- feature availability derivation,
- downgrade logic.

This package turns raw host discovery into semantic product capability.

<a id="arch-5-7"></a>
### 5.7 `packages/mcp_toolkit`

Owns:

- tool definition helpers,
- tool metadata,
- tool registration,
- tool input validation,
- tool result marshaling,
- dry-run helpers,
- artifact response shaping.

<a id="arch-5-8"></a>
### 5.8 `packages/job_runtime`

Owns:

- job state machine,
- queue handling,
- retries,
- cancellation,
- batch manifests,
- execution history.

<a id="arch-5-9"></a>
### 5.9 `packages/policy_engine`

Owns:

- risk classification,
- approval policies,
- path policies,
- macro allowlists,
- mutation gating,
- redaction policies.

<a id="arch-5-10"></a>
### 5.10 `packages/artifact_store`

Owns:

- artifact IDs,
- storage backends,
- naming rules,
- provenance metadata,
- retention strategy,
- lookup APIs.

<a id="arch-5-11"></a>
### 5.11 `packages/agent_graph`, `packages/agent_memory`, `packages/agent_eval`

Own:

- LangGraph state schemas and compiled graphs,
- checkpointer integration,
- agent memory strategy,
- evaluation harnesses,
- scenario datasets,
- prompt and policy regression suites.

<a id="arch-5-12"></a>
### 5.12 `packages/observability`

Owns:

- log schema,
- correlation IDs,
- LangSmith integration,
- metrics emitters,
- trace helpers,
- support bundle assembly.

<a id="arch-6"></a>
## 6. Canonical contracts and data model

### 6.1 Public transport contracts

All interface layers must rely on stable Pydantic models for:

- `ToolRequest`
- `ToolResponse`
- `ToolError`
- `WorkerOperationRequest`
- `WorkerOperationResponse`
- `ArtifactRef`
- `JobSummary`
- `ApprovalRequestPayload`
- `ApprovalDecisionPayload`
- `CapabilityProfile`

### 6.2 Contract versioning

- every public contract carries a semantic version,
- breaking changes require new versions, not silent edits,
- replay fixtures must pin the contract version they were recorded with,
- tool metadata must declare min/max supported contract versions when needed.

### 6.3 Error model

Every error exposed outside a module boundary must include:

- error code,
- message,
- domain,
- retryability,
- source layer,
- correlation ID,
- optional details payload.

No raw stack trace should be part of the public API contract.

<a id="arch-7"></a>
## 7. MCP server architecture

### 7.1 Responsibilities

The MCP server is the **public execution surface** of the product.

It must:

- register tools,
- validate input/output schemas,
- resolve capability gates,
- call application use cases,
- orchestrate worker requests,
- attach artifacts and correlation IDs,
- enforce dry-run and policy behavior,
- remain agnostic to whether the worker is mock, replay, or COM.

### 7.2 Internal structure

```text
apps/mcp_server/src/vibe_catia_mcp_server/
├── main.py
├── config.py
├── dependency_injection.py
├── server.py
├── tool_groups/
│   ├── environment.py
│   ├── session.py
│   ├── document.py
│   ├── product.py
│   ├── part.py
│   ├── drawing.py
│   ├── measurement.py
│   ├── export.py
│   ├── job.py
│   ├── report.py
│   ├── macro.py
│   ├── approval.py
│   └── admin.py
├── middleware/
│   ├── correlation.py
│   ├── validation.py
│   ├── policy.py
│   ├── logging.py
│   └── artifacts.py
└── presenters/
    ├── tool_response.py
    └── errors.py
```

### 7.3 Tool design rules

- one tool = one clear unit of responsibility,
- tools call application services, not worker adapters directly,
- tools must return structured content first, prose second,
- tools must expose artifacts by reference, not inline binary blobs,
- mutating tools must support dry-run unless impossible for technical reasons,
- unsupported operations must return capability-aware rejection, not generic failure.

<a id="arch-8"></a>
## 8. Worker architecture

### 8.1 Worker protocol

The worker protocol is transport-neutral and operation-based:

```python
execute(operation: str, payload: BaseModel, context: WorkerContext) -> WorkerOperationResponse
```

`operation` examples:

- `environment.snapshot`
- `session.attach`
- `document.open`
- `product.scan_structure`
- `part.scan_health`
- `export.run`
- `macro.execute`

### 8.2 Worker response envelope

Every worker response includes:

- `ok`
- `operation`
- `capability_profile_version`
- `data`
- `artifacts`
- `warnings`
- `logs`
- `error` (optional)
- `timing`

### 8.3 COM worker runtime model

The COM worker must run in Windows and enforce a strict serialized automation model:

- one dedicated automation thread/apartment for CATIA COM access,
- no concurrent COM writes from multiple threads,
- command queue with timeout and cancellation semantics,
- session health checks before and after risky operations,
- startup/bootstrap path separate from job execution path,
- explicit recovery flow for stuck or crashed sessions.

### 8.4 Why Python for COM worker

Python with `pywin32` is selected because:

- it aligns with the product’s chosen application language,
- it reduces cognitive overhead across MCP, agent, and worker code,
- it supports fast iteration on COM bindings and macro bridges,
- it simplifies shared contract usage across mock, replay, and COM runtimes.

### 8.5 Macro execution path

Macro execution is not a side channel. It is a first-class worker domain:

- macros are registered,
- metadata is versioned,
- macro input/output is wrapped in contract models,
- approval policy can target macro families,
- artifacts and logs are captured like native operations.

<a id="arch-9"></a>
## 9. Plugin system

### 9.1 Goals

Plugins prevent the core from becoming a hardcoded pile of CATIA special cases.

### 9.2 Plugin boundaries

Each plugin may contribute:

- tool registrations,
- application services,
- worker operation handlers,
- capability mappers,
- report templates,
- policy hints,
- tests and fixtures.

### 9.3 Mandatory plugin interfaces

Each plugin implements:

- `plugin_id`
- `plugin_version`
- `register_tools(registry)`
- `register_use_cases(container)`
- `register_worker_handlers(registry)`
- `register_capability_rules(registry)`
- `register_policy_hints(registry)`
- `register_fixtures(registry)`

### 9.4 Recommended first-party plugins

- `catia_core`
- `catia_product`
- `catia_part`
- `catia_drafting`
- `catia_measurement`
- `catia_export`
- `catia_macro_bridge`
- `standards_qa`

<a id="arch-10"></a>
## 10. Capability and compatibility architecture

### 10.1 Capability profile

A capability profile is the semantic snapshot of what the current runtime can actually do.

It combines:

- detected CATIA release,
- worker version,
- known plugin support,
- discovered export formats,
- available workbenches,
- policy restrictions,
- macro availability.

### 10.2 Compatibility strategy

Compatibility is implemented through three layers:

1. **Raw discovery** from the worker.
2. **Normalization** into product-level capability flags.
3. **Policy resolution** that decides whether a tool is available, degraded, or blocked.

### 10.3 Release support strategy

Support for new CATIA releases should add:

- raw discovery updates,
- compatibility maps,
- replay fixtures,
- contract tests,
- plugin-specific deltas.

No release support may be added by scattered `if release == ...` checks across the codebase.

<a id="arch-11"></a>
## 11. Job and artifact architecture

### 11.1 Job state machine

Recommended states:

- `queued`
- `running`
- `waiting_approval`
- `completed`
- `completed_with_warnings`
- `failed`
- `cancelled`
- `rolled_back`

### 11.2 Artifact layout

```text
artifacts/
└── {job_id}/
    ├── job.json
    ├── logs/
    ├── reports/
    ├── exports/
    ├── backups/
    ├── traces/
    └── fixtures/
```

### 11.3 Naming rules

Artifact names must encode:

- timestamp,
- job ID,
- item ID where relevant,
- artifact class,
- semantic suffix.

No anonymous temp file may be used as a durable artifact.

<a id="arch-12"></a>
## 12. LangGraph agent architecture

### 12.1 Agent stack role split

- **LangChain**: model bindings, tool adapters, common abstractions.
- **LangGraph**: orchestration, subgraphs, persistence, resumability, approval branching.
- **LangSmith**: tracing, debugging, evaluations, regression analysis.

### 12.2 Graph structure

Recommended top-level graph:

```text
intake
  -> capability_check
  -> planning
  -> inspection
  -> proposal
  -> approval_gate
  -> execution
  -> verification
  -> reporting
  -> done
```

### 12.3 Subgraph strategy

Use subgraphs for:

- capability-aware inspection,
- export jobs,
- safe mutation plans,
- standards/QA sweeps,
- replay-based regression scenarios.

Each subgraph owns its local state but writes summarized outputs back to parent state.

### 12.4 Agent role boundaries

The first-party agent must distinguish:

- planner,
- CATIA inspector,
- mutation executor,
- verifier,
- approval coordinator,
- report synthesizer.

This separation prevents one large prompt from becoming a brittle all-purpose controller.

### 12.5 Checkpointing

The graph must be compiled with a checkpointer backend for:

- long-running sessions,
- human approvals,
- retries,
- failure recovery,
- time-travel debugging in development.

<a id="arch-13"></a>
## 13. LangSmith observability and evaluation architecture

### 13.1 Trace model

The system should emit traces for:

- user request,
- agent planning,
- each MCP tool call,
- worker operations,
- approval decisions,
- final synthesis.

### 13.2 Evaluation lanes

Maintain separate eval suites for:

- contract compliance,
- routing correctness,
- approval correctness,
- mutation plan safety,
- replay consistency,
- report quality.

### 13.3 Redaction

Traces and stored examples must pass through policy-aware masking before upload when configured.

<a id="arch-14"></a>
## 14. Security architecture

### 14.1 Core controls

- secret injection only through environment/config,
- path restrictions for outputs and backups,
- risk-based tool gating,
- macro allowlists,
- approval gates for guarded writes,
- explicit policy engine for unsafe categories.

### 14.2 Failure mode preference

The architecture must prefer:

- rejection with reason,
- degraded capability,
- read-only fallback,

over silent best-effort mutation.

<a id="arch-15"></a>
## 15. Testing architecture

### 15.1 Test layers

- **Unit tests**: pure domain, application, policy, and schema logic.
- **Contract tests**: tool schemas and worker protocol conformance.
- **Integration tests**: MCP server with mock/replay workers.
- **Replay tests**: deterministic real-session reproductions.
- **Agent tests**: graph routing, approval paths, policy outcomes.
- **E2E tests**: controlled end-to-end flows with designated environments.

### 15.2 Mandatory contract parity

For any operation implemented in COM worker, there must be at least:

- one mock fixture,
- one replay fixture or parity assertion plan,
- one contract test,
- one MCP tool test if publicly exposed.

### 15.3 CI strategy

Linux CI runs:

- lint,
- typing,
- unit tests,
- contract tests,
- mock/replay integration tests,
- agent tests,
- evaluation smoke tests.

Windows CI or controlled validation hosts run:

- COM worker contract suite,
- selected integration tests,
- release qualification jobs.

<a id="arch-16"></a>
## 16. Packaging and deployment architecture

### 16.1 Packaging split

- Linux-safe apps and packages are installable on Linux or Windows.
- `worker_com` and any COM dependencies are installable only on Windows.
- Packaging metadata must express optional dependency groups.

### 16.2 Deployment targets

- local developer mode,
- Windows operator workstation,
- Windows service host,
- CI runners,
- future orchestrated environments.

### 16.3 Configuration overlays

Configuration precedence should be:

1. environment variables,
2. deployment file overrides,
3. repo defaults,
4. package defaults.

<a id="arch-17"></a>
## 17. Codex optimization architecture

### 17.1 Why this matters

This repo is intended for long-horizon agentic development. Codex must be able to stay aligned to requirements, architecture, and task sequencing over many sessions.

### 17.2 Officially aligned repo guidance pattern

The repo should use:

- root `AGENTS.md` for always-on project guidance,
- `.codex/config.toml` for project config and multi-agent roles,
- `.agents/skills/*/SKILL.md` for on-demand specialist skills,
- `.agents/roles/*.toml` for multi-agent role configuration.

### 17.3 `AGENTS.md` design

`AGENTS.md` should remain concise and authoritative. It must:

- tell Codex which documents are source of truth,
- define required update behavior for requirements/architecture/checklist,
- prohibit scope drift and undocumented work,
- instruct Codex to use the specialized skills when relevant.

Do **not** copy the entire requirements spec into `AGENTS.md`; reference it.

### 17.4 Skill design

Each skill should be narrow and activation-oriented:

- one skill = one job,
- imperative steps,
- explicit inputs/outputs,
- no broad vague instructions,
- no overlap unless intentionally layered.

### 17.5 Role design

Each multi-agent role should be opinionated and bounded:

- planner,
- CATIA architect,
- MCP toolsmith,
- COM worker engineer,
- LangGraph engineer,
- QA auditor.

Prefer read-only or scoped-write roles rather than a large pool of generic writers.

<a id="arch-18"></a>
## 18. Code quality rules

- Python type hints are mandatory across public functions.
- Pydantic models define transport boundaries.
- Domain logic may not depend on framework globals.
- Async boundaries must be explicit and documented.
- Logging must be structured, not printf-style sprawl.
- No hidden mutable module state for session control.
- Every new feature updates docs, tests, and checklist traceability.
- Windows-specific imports must be isolated behind platform guards.
- Any workaround requires a named TODO issue and an exit plan.

<a id="arch-19"></a>
## 19. Change management rules

A feature is not complete until all of the following are true:

- requirements traceability exists,
- architecture impact is documented or explicitly “none,”
- schemas are versioned,
- tests exist at the proper layer,
- Codex guidance remains correct,
- artifacts and observability behavior are defined,
- no unsupported shortcut bypasses the worker protocol.

<a id="arch-20"></a>
## 20. Recommended implementation sequence

1. contracts,
2. domain and application core,
3. worker protocol,
4. mock and replay workers,
5. MCP server,
6. capability registry,
7. policy engine and artifact store,
8. first-party plugins,
9. LangGraph agent,
10. COM worker,
11. evals and hardening,
12. deployment and runbooks.

This sequence is reflected in `SOFTWARE-CHECKLIST.md`.
