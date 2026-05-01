# SOFTWARE REQUIREMENTS — Vibe CATIA Platform

Version: 1.0  
Status: Baseline specification  
Primary target: CATIA V5 R24 on Windows  
Secondary target: additional CATIA V5 releases through capability detection and compatibility layers

---

## 1. Purpose

This document defines the complete product requirements for **Vibe CATIA Platform**: a production-grade software system composed of:

1. a **full CATIA MCP platform**,
2. a **Windows execution layer** that automates CATIA through COM and macro bridges,
3. a **Linux-friendly development and test strategy** using mock and replay workers,
4. a **LangChain + LangGraph + LangSmith agent system** that operates over the MCP layer,
5. a **Codex-optimized repository structure** for long-horizon software development.

This is **not** an MVP specification. The target is a maintainable, extensible, production-ready platform intended to support a large and growing CATIA automation surface without architectural rework.

<a id="req-2"></a>
## 2. Product vision

The platform shall allow engineering teams to treat CATIA as a programmable, inspectable, automatable system rather than a purely interactive desktop application.

The resulting product shall:

- expose CATIA capabilities as stable, typed MCP tools,
- discover what a given CATIA installation can actually do,
- let an expert agent diagnose and execute engineering workflows safely,
- reduce investigation, export, validation, and repetitive modeling effort,
- preserve auditability, approvals, backups, and deterministic artifacts,
- support local development on Linux even when CATIA execution happens on Windows.

<a id="req-3"></a>
## 3. Product principles

### 3.1 Core principles

- **Contract-first**: every tool, worker call, artifact, and agent hand-off must have explicit schemas.
- **Capability-aware**: the system must never assume a CATIA feature exists; it must detect and expose availability.
- **Safety-by-default**: read-only diagnosis is the default; mutations require explicit safety policy and traceability.
- **Replayable**: every meaningful execution path must be testable with mocks or recorded sessions.
- **Composable**: CATIA automation, MCP exposure, and the LangGraph agent must remain separable layers.
- **Traceable**: all product decisions, code changes, and automation actions must be explainable after the fact.
- **No hidden debt**: no “temporary” bypass that violates contracts, typing, tests, or module boundaries.

### 3.2 Explicit non-goals

The product does **not** assume that it can reliably automate arbitrary CATIA UI clicks via RPA.  
The product does **not** claim that every engineering decision can be automated without human judgment.  
The product does **not** hardcode support for client-specific PDM/PLM unless the integration is explicitly implemented as a plugin.

<a id="req-4"></a>
## 4. Scope and system context

### 4.1 In-scope system surfaces

- CATIA V5 desktop automation through COM.
- CATIA macro execution through CATScript/VBA-compatible bridges.
- MCP tool exposure for CATIA capabilities.
- Windows worker runtime for real execution.
- Mock and replay execution for Linux development.
- LangChain/LangGraph/LangSmith based agent layer.
- Codex repository guidance, multi-agent setup, and skill packaging.
- Artifact generation: reports, exports, logs, traces, backups.
- Batch job orchestration and approval-governed mutation flows.

### 4.2 Out-of-scope until explicitly implemented

- Direct support for CATIA V6 / 3DEXPERIENCE unless added by compatibility plugins.
- Unbounded PDM/PLM support without dedicated integration modules.
- Raw RPA-based UI automation as the default strategy.
- Autonomous mutation with no approval or rollback path.

<a id="req-5"></a>
## 5. Stakeholders and user roles

- **Platform developer**: builds MCP, worker, and agent services.
- **CATIA domain engineer**: validates modeled behavior, workbench expectations, exports, and reports.
- **Automation operator**: runs batch jobs, diagnostics, or approval workflows.
- **Engineering lead**: reviews audit history, evidence packages, and safety policies.
- **Client IT / CAD admin**: manages Windows runtime, CATIA installation, licensing, and workstation permissions.

<a id="req-6"></a>
## 6. Supported operating modes

- **Mode A — Mock development**: Linux or Windows, no CATIA required, mock/replay worker active.
- **Mode B — Diagnostic runtime**: Windows + CATIA, read-only inspection and artifact generation.
- **Mode C — Controlled mutation runtime**: Windows + CATIA, guarded write operations with backup and approvals.
- **Mode D — Batch automation runtime**: queued execution over files, folders, or curated job manifests.
- **Mode E — Agent-guided runtime**: LangGraph orchestrates planning, inspection, approval, execution, and reporting.

<a id="req-7"></a>
## 7. Functional requirements

<a id="req-7-1"></a>
### 7.1 Platform governance and traceability

- **FR-PFM-001**: The platform shall define versioned product documents, architecture documents, and delivery checklists in-repository.
- **FR-PFM-002**: The platform shall maintain stable requirement identifiers for traceability from code, tests, and tasks.
- **FR-PFM-003**: The platform shall reject undocumented features in CI when they bypass declared contracts or schemas.
- **FR-PFM-004**: The platform shall provide machine-readable tool manifests and compatibility metadata.
- **FR-PFM-005**: The platform shall support repo-level Codex guidance and project skills under `.agents/skills`.
- **FR-PFM-006**: The platform shall support project-scoped Codex multi-agent role configuration.

<a id="req-7-2"></a>
### 7.2 Environment discovery and capability detection

- **FR-ENV-001**: The platform shall capture an environment snapshot covering OS, Python runtime, CATIA version, worker version, and active configuration.
- **FR-ENV-002**: The platform shall detect the CATIA release and expose it in a normalized compatibility object.
- **FR-ENV-003**: The platform shall detect available workbenches, licenses, export routes, and optional plugin capabilities where programmatically discoverable.
- **FR-ENV-004**: The platform shall distinguish between “supported by product,” “available on host,” and “currently usable in active session.”
- **FR-ENV-005**: The platform shall publish capability flags so tools can be hidden, downgraded, or rejected safely.
- **FR-ENV-006**: The platform shall serialize environment and capability state into artifacts suitable for audit and support.
- **FR-ENV-007**: The platform shall let the agent reason about missing capabilities before proposing actions.

<a id="req-7-3"></a>
### 7.3 Session and runtime control

- **FR-SES-001**: The worker shall manage a single CATIA automation session safely under a serialized execution model.
- **FR-SES-002**: The worker shall expose session lifecycle operations: ping, start, attach, recover, shutdown, and health status.
- **FR-SES-003**: The worker shall enforce a queue for COM work to avoid unsafe concurrent access.
- **FR-SES-004**: The worker shall expose worker state, job state, and last-known CATIA session diagnostics.
- **FR-SES-005**: The worker shall support per-job timeouts, cancellation requests, and terminal failure states.
- **FR-SES-006**: The system shall detect stale or broken sessions and recover or fail with an explicit reason code.
- **FR-SES-007**: The system shall record execution timestamps, duration, and correlation identifiers for all jobs.

<a id="req-7-4"></a>
### 7.4 Document lifecycle

- **FR-DOC-001**: The platform shall open, create, save, save-as, close, and inspect CATIA documents through the worker.
- **FR-DOC-002**: The platform shall identify document type, path, title, active state, modified state, and parent relationships.
- **FR-DOC-003**: The platform shall create pre-mutation backups using deterministic naming and artifact registration.
- **FR-DOC-004**: The platform shall support temporary workspace copies for destructive or exploratory operations.
- **FR-DOC-005**: The platform shall register every input and output file used by a job.
- **FR-DOC-006**: The platform shall detect missing files, locked files, and path access failures.
- **FR-DOC-007**: The platform shall expose document metadata in typed MCP responses.

<a id="req-7-5"></a>
### 7.5 Product structure and dependency graph

- **FR-PRD-001**: The platform shall inspect CATProduct trees including instances, references, nesting, and document linkage.
- **FR-PRD-002**: The platform shall produce a normalized dependency graph for assemblies and related documents.
- **FR-PRD-003**: The platform shall report broken references, unresolved links, path mismatches, and missing components.
- **FR-PRD-004**: The platform shall extract component metadata such as name, part number, revision-like properties, and file path where available.
- **FR-PRD-005**: The platform shall support filtered scans by depth, node type, and failure state.
- **FR-PRD-006**: The platform shall emit product structure as JSON and optional report artifacts.
- **FR-PRD-007**: The platform shall support diffable structure reports for before/after comparison.

<a id="req-7-6"></a>
### 7.6 Part, parameter, and modeling domain operations

- **FR-PART-001**: The platform shall inspect CATPart structures including bodies, hybrid bodies, sketches, relations, parameters, and update status where exposed.
- **FR-PART-002**: The platform shall expose parameter read/write operations with type validation and units awareness.
- **FR-PART-003**: The platform shall inspect formulas, relations, publications, and selected knowledgeware objects when programmatically accessible.
- **FR-PART-004**: The platform shall expose modeling operations only when the target workbench and API surface are available.
- **FR-PART-005**: The platform shall support feature-level health scans and identify update failures or unresolved references where available.
- **FR-PART-006**: The platform shall record which mutations were executed, skipped, rejected, or downgraded due to capabilities.
- **FR-PART-007**: The platform shall separate safe deterministic edits from expert-review-required edits.
- **FR-PART-008**: The platform shall allow plugin modules to add support for specific CATIA modeling domains without changing the core worker contract.
- **FR-PART-009**: The platform shall never claim support for a modeling domain that the active capability profile does not expose.

<a id="req-7-7"></a>
### 7.7 Drawing and drafting operations

- **FR-DRW-001**: The platform shall identify CATDrawing documents and expose sheet/view metadata where accessible.
- **FR-DRW-002**: The platform shall support export of drawing outputs to supported formats such as PDF and DXF where available.
- **FR-DRW-003**: The platform shall register drafting exports as first-class artifacts with provenance.
- **FR-DRW-004**: The platform shall support inspection-oriented reporting for drawing health and metadata.
- **FR-DRW-005**: The platform shall degrade gracefully when drafting capabilities are unavailable.

<a id="req-7-8"></a>
### 7.8 Measurements, properties, and derived information

- **FR-MEA-001**: The platform shall expose mass-property and measurement operations when available through the active capability set.
- **FR-MEA-002**: The platform shall return measurement results with units, calculation source, and confidence/availability metadata.
- **FR-MEA-003**: The platform shall support bounding box, center of gravity, or similar derived outputs when programmatically available.
- **FR-MEA-004**: The platform shall distinguish “not available,” “not applicable,” and “failed” result states.

<a id="req-7-9"></a>
### 7.9 Export and translation

- **FR-EXP-001**: The platform shall support export to all formats supported by the detected CATIA installation and enabled product plugins.
- **FR-EXP-002**: Export operations shall validate output path policy, overwrite policy, and preconditions before execution.
- **FR-EXP-003**: Export results shall include output path, output format, source document, and execution status.
- **FR-EXP-004**: The platform shall support export profiles and named option presets.
- **FR-EXP-005**: The platform shall support single-file, assembly-aware, and batch export modes when feasible.
- **FR-EXP-006**: Failed exports shall preserve sufficient evidence for retry or support.

<a id="req-7-10"></a>
### 7.10 Batch jobs and orchestration

- **FR-JOB-001**: The platform shall execute queued jobs with typed payloads and deterministic status transitions.
- **FR-JOB-002**: Batch jobs shall support directories, manifests, or agent-generated execution plans as input.
- **FR-JOB-003**: The job system shall support dry-run, partial success, retry, and resume semantics.
- **FR-JOB-004**: Batch execution shall isolate each item’s artifacts, logs, and failure state.
- **FR-JOB-005**: The platform shall expose job summaries and item-level results through MCP and agent interfaces.

<a id="req-7-11"></a>
### 7.11 Reporting and evidence artifacts

- **FR-RPT-001**: Every meaningful job shall be able to emit a structured JSON result.
- **FR-RPT-002**: The platform shall support human-readable report generation in Markdown, HTML, or PDF-ready intermediate formats.
- **FR-RPT-003**: Reports shall include correlation IDs, source inputs, worker version, capability snapshot, and decision summary.
- **FR-RPT-004**: Reports shall distinguish observed facts from inferred conclusions.
- **FR-RPT-005**: The platform shall store and reference generated artifacts through a consistent artifact registry.
- **FR-RPT-006**: The platform shall support before/after evidence packages for mutation workflows.

<a id="req-7-12"></a>
### 7.12 Safe mutation, approvals, and rollback

- **FR-FIX-001**: Read-only inspection must remain available independently of mutation capability.
- **FR-FIX-002**: Every mutation workflow shall require explicit safety classification.
- **FR-FIX-003**: The system shall classify operations at least as `read_only`, `safe_write`, `guarded_write`, or `unsupported`.
- **FR-FIX-004**: Safe and guarded writes shall require backup generation before CATIA document mutation.
- **FR-FIX-005**: Guarded writes shall support human approval checkpoints before execution.
- **FR-FIX-006**: Mutation results shall describe actual changes, not only intended changes.
- **FR-FIX-007**: The platform shall support revert-to-backup and artifact-driven rollback workflows.
- **FR-FIX-008**: The agent shall be able to propose a mutation plan without executing it.

<a id="req-7-13"></a>
### 7.13 Macro bridge

- **FR-MAC-001**: The platform shall support invocation of approved macros through a versioned macro registry.
- **FR-MAC-002**: Macro execution shall use typed inputs and typed outputs where feasible.
- **FR-MAC-003**: Macro capabilities shall be exposed through the same capability detection layer as native worker operations.
- **FR-MAC-004**: Macro execution shall produce logs, return codes, and artifact registration.
- **FR-MAC-005**: Macro registration shall declare scope, risk class, prerequisites, and supported CATIA releases.
- **FR-MAC-006**: Unapproved or unknown macros shall not be executable through the public MCP surface.

<a id="req-7-14"></a>
### 7.14 MCP interface and tool catalog

- **FR-MCP-001**: The product shall expose a stable MCP server with versioned tool schemas.
- **FR-MCP-002**: Every MCP tool shall have explicit input and output models, error envelopes, and artifact references.
- **FR-MCP-003**: Tools shall be grouped by domain: environment, session, document, product, part, drawing, measurement, export, job, report, macro, approval, and admin.
- **FR-MCP-004**: Tool discovery shall expose capability tags and risk classification metadata.
- **FR-MCP-005**: The MCP layer shall translate domain errors into structured machine-readable responses.
- **FR-MCP-006**: The MCP layer shall support deterministic dry-run behavior for tools that mutate state.
- **FR-MCP-007**: The tool catalog shall evolve through versioned contracts, not breaking edits in place.
- **FR-MCP-008**: The MCP layer shall be usable both by external clients and the first-party LangGraph agent.

<a id="req-7-15"></a>
### 7.15 Mock, record, and replay execution

- **FR-MOCK-001**: The product shall include a mock worker implementing the same worker contract as the COM worker.
- **FR-MOCK-002**: The mock worker shall simulate realistic CATIA responses, errors, and latency.
- **FR-MOCK-003**: The product shall support record/replay fixtures captured from real worker sessions.
- **FR-MOCK-004**: Replay fixtures shall be versioned and traceable to capability profiles and source CATIA releases.
- **FR-MOCK-005**: CI shall be able to validate the MCP server and LangGraph agent without a CATIA installation.

<a id="req-7-16"></a>
### 7.16 Agent application (LangChain, LangGraph, LangSmith)

- **FR-AGT-001**: The product shall include a first-party agent system built on LangChain + LangGraph.
- **FR-AGT-002**: The agent shall use the MCP tool surface as its primary execution interface for CATIA work.
- **FR-AGT-003**: The agent shall separate planning, inspection, proposal, approval handling, execution, and verification concerns.
- **FR-AGT-004**: The agent system shall support subgraphs and specialist agents for domain-specific tasks.
- **FR-AGT-005**: The system shall support state persistence and resumability for long-running workflows.
- **FR-AGT-006**: The agent shall emit structured reasoning artifacts such as plans, findings, approvals requested, and execution summaries.
- **FR-AGT-007**: The agent shall be able to operate in read-only mode.
- **FR-AGT-008**: The agent shall be able to operate against mock, replay, or real workers without changing graph contracts.
- **FR-AGT-009**: The agent shall enforce tool and policy constraints before calling mutation tools.

<a id="req-7-17"></a>
### 7.17 Human-in-the-loop and approval workflows

- **FR-HITL-001**: The system shall support approval requests before guarded writes.
- **FR-HITL-002**: Approval requests shall include the proposed plan, risk class, affected files, and backup path.
- **FR-HITL-003**: The system shall allow approve, reject, or request-modification outcomes.
- **FR-HITL-004**: Approval decisions shall be persisted with timestamp and operator metadata.
- **FR-HITL-005**: Rejected approvals shall terminate or reroute workflow branches cleanly.

<a id="req-7-18"></a>
### 7.18 Security and policy control

- **FR-SEC-001**: The system shall support secrets through environment-based configuration, never hardcoded in repo files.
- **FR-SEC-002**: The system shall support path allowlists, output root policies, and protected directories.
- **FR-SEC-003**: The system shall classify tools by risk and enforce approval policy consistently.
- **FR-SEC-004**: The platform shall redact or mask sensitive content in traces and logs where configured.
- **FR-SEC-005**: Macro and plugin loading shall be governed by explicit registry policy.
- **FR-SEC-006**: The system shall fail closed on unsupported dangerous operations.

<a id="req-7-19"></a>
### 7.19 Observability, evaluation, and supportability

- **FR-OBS-001**: Every job, worker call, and agent run shall emit structured logs.
- **FR-OBS-002**: The agent system shall emit LangSmith traces for runs, subruns, and decision nodes.
- **FR-OBS-003**: The system shall support correlation IDs across MCP, worker, and agent layers.
- **FR-OBS-004**: The platform shall support regression evaluation datasets for agent behaviors and worker contract compliance.
- **FR-OBS-005**: The system shall capture metrics for latency, error rate, queue depth, retries, and approval outcomes.
- **FR-OBS-006**: Diagnostic bundles shall be exportable for support cases.

<a id="req-7-20"></a>
### 7.20 Deployment, packaging, and operations

- **FR-OPS-001**: The codebase shall support local development, CI, and production packaging without divergent source trees.
- **FR-OPS-002**: The product shall package Linux-safe components separately from Windows-only components.
- **FR-OPS-003**: The product shall support Windows worker installation and service execution.
- **FR-OPS-004**: The product shall expose health endpoints or equivalent diagnostics for long-running services.
- **FR-OPS-005**: The system shall support environment-specific configuration overlays.
- **FR-OPS-006**: Artifact storage, replay data, and logs shall be configurable by deployment environment.

<a id="req-7-21"></a>
### 7.21 Extensibility and compatibility

- **FR-EXT-001**: New tool domains shall be addable through plugins without rewriting the MCP core.
- **FR-EXT-002**: New CATIA releases shall be onboarded through capability maps, adapter extensions, and contract tests.
- **FR-EXT-003**: Client-specific plugins shall remain isolated from the shared product core.
- **FR-EXT-004**: Unsupported operations shall be representable without breaking the public API.
- **FR-EXT-005**: The compatibility layer shall permit version-conditional behavior with explicit declarations and tests.

<a id="req-8"></a>
## 8. Tool catalog requirements

The product shall expose a broad, versioned tool catalog. The exact list evolves, but the following domains are mandatory.

### 8.1 Mandatory tool groups

- `environment.*`
- `session.*`
- `document.*`
- `product.*`
- `part.*`
- `drawing.*`
- `measurement.*`
- `export.*`
- `job.*`
- `report.*`
- `macro.*`
- `approval.*`
- `admin.*`

### 8.2 Tool metadata requirements

Each tool shall declare:

- stable tool name,
- semantic version,
- domain,
- risk classification,
- capability dependencies,
- input schema,
- output schema,
- error schema,
- artifact schema,
- dry-run support flag,
- mock support flag,
- replay support flag.

<a id="req-9"></a>
## 9. Data and artifact requirements

### 9.1 Canonical entities

The platform shall model at least these canonical entities:

- `CapabilityProfile`
- `WorkerSession`
- `WorkerOperation`
- `McpToolSpec`
- `Job`
- `JobItem`
- `Artifact`
- `ApprovalRequest`
- `ApprovalDecision`
- `BackupRecord`
- `ReplayFixture`
- `AgentRun`
- `EvaluationRun`

### 9.2 Artifact classes

The artifact registry shall support at least:

- structured JSON results,
- Markdown/HTML reports,
- export files,
- backup files,
- trace bundles,
- replay fixtures,
- screenshots or image-like evidence when added later,
- log bundles.

<a id="req-10"></a>
## 10. Non-functional requirements

<a id="req-10-1"></a>
### 10.1 Reliability

- **NFR-REL-001**: No public API shall rely on ambiguous ad-hoc dictionaries where typed models are feasible.
- **NFR-REL-002**: Worker failures shall not corrupt job state or artifact registration.
- **NFR-REL-003**: Every mutation path shall produce a pre-change backup.
- **NFR-REL-004**: The platform shall support resumable agent and batch execution where workflow state permits.
- **NFR-REL-005**: Contract and integration test suites shall run in CI.

<a id="req-10-2"></a>
### 10.2 Maintainability

- **NFR-MNT-001**: The codebase shall use modular package boundaries aligned to domains and runtime roles.
- **NFR-MNT-002**: Windows-only logic shall remain isolated from Linux-safe modules.
- **NFR-MNT-003**: Every package shall have a single clear responsibility.
- **NFR-MNT-004**: Public contracts shall be documented and versioned.
- **NFR-MNT-005**: Feature additions shall update requirements, architecture, and checklist traceability.

<a id="req-10-3"></a>
### 10.3 Testability

- **NFR-TST-001**: Mock execution shall be first-class, not a bolt-on.
- **NFR-TST-002**: Record/replay fixtures shall be reproducible and reviewable.
- **NFR-TST-003**: Domain logic shall be unit-testable without COM.
- **NFR-TST-004**: Agent graphs shall have deterministic test harnesses for policy gates and routing.
- **NFR-TST-005**: Tool schemas shall be contract-tested.

<a id="req-10-4"></a>
### 10.4 Security and compliance

- **NFR-SEC-001**: Logs and traces shall support configurable redaction.
- **NFR-SEC-002**: The system shall support least-privilege runtime defaults.
- **NFR-SEC-003**: Dangerous or unsupported operations shall fail closed with explicit reasons.
- **NFR-SEC-004**: Project configuration shall not require secrets committed to source control.

<a id="req-10-5"></a>
### 10.5 Performance and scale

- **NFR-PERF-001**: The system shall support long-running batch jobs without losing correlation or artifacts.
- **NFR-PERF-002**: Agent orchestration shall be able to resume long workflows rather than restart from scratch.
- **NFR-PERF-003**: The job system shall surface queue depth and execution latency.
- **NFR-PERF-004**: Large product scans shall support filtered or incremental strategies where possible.

<a id="req-10-6"></a>
### 10.6 Observability

- **NFR-OBS-001**: Every externally visible request shall carry a correlation ID.
- **NFR-OBS-002**: Every agent run shall be traceable end-to-end through LangSmith or equivalent instrumentation.
- **NFR-OBS-003**: CI shall publish test and evaluation evidence suitable for regression analysis.

<a id="req-11"></a>
## 11. Acceptance criteria

The product is acceptable only when all of the following are true:

- The MCP server can run against mock and real workers through one stable contract.
- The worker can discover capabilities and expose them to tools and the agent.
- The system can inspect CATIA documents and assemblies without UI automation hacks.
- The system can execute guarded exports and safe writes with backups and evidence.
- The LangGraph agent can plan, inspect, request approval, execute, and verify.
- LangSmith traces capture cross-layer execution for debugging and evaluation.
- Codex can operate effectively over the repository with project instructions, skills, and role configs.
- The codebase can evolve to new CATIA releases or client plugins without restructuring the core.

<a id="req-12"></a>
## 12. Deliverable expectations

The complete product shall eventually include, at minimum:

- repository source code,
- Windows worker runtime,
- MCP server runtime,
- LangGraph agent runtime,
- mock/replay infrastructure,
- tests across all layers,
- docs for operators and developers,
- Codex repo guidance and reusable skills,
- deployment assets,
- sample fixtures and evaluation suites.

<a id="req-13"></a>
## 13. Traceability guidance

All implementation planning and work tracking must reference:

- the requirement ID(s) from this document,
- the architecture section(s) from `SOFTWARE-ARCHITECTURE.md`,
- the execution phase(s) from `SOFTWARE-CHECKLIST.md`.

No implementation item should exist without traceability to this specification.

<a id="req-14"></a>
## 14. Open expansion lanes

The following future additions are explicitly anticipated by this specification and must remain architecturally possible:

- client-specific PDM/PLM connectors,
- richer CATIA domain plugins,
- evaluation-driven agent tuning,
- GUI/operator console,
- cloud coordination for batch orchestration,
- hybrid MCP compositions involving external tools.
