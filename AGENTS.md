# AGENTS.md

## Project identity

This repository builds **Vibe CATIA Platform**: a complete CATIA MCP platform plus a LangChain/LangGraph/LangSmith agent system.

## Source of truth

Before making changes, always consult these files in this order:

1. `SOFTWARE-REQUIREMENTS.md`
2. `SOFTWARE-ARCHITECTURE.md`
3. `SOFTWARE-CHECKLIST.md`

If work conflicts with them, update docs first (with traceability) or stop and report the conflict.

## Required working rules

- Do not implement undocumented features.
- Do not collapse Windows COM details into Linux-safe packages.
- Do not bypass typed contracts with loose dict payloads where a model should exist.
- Do not add CATIA-specific behavior directly in the MCP server if it belongs in plugins, application services, or worker handlers.
- Do not mutate CATIA documents without backup, policy, and traceability support.
- Keep this file concise; keep deep detail in the three software docs.
- When requirements, architecture, or checklist drift, update all affected files in the same change.
- Every meaningful code change must update tests at the correct layer.
- Prefer narrow, reviewable changes over broad rewrites.

## Traceability discipline

- Link implementation work to requirement IDs.
- Link module or boundary changes to architecture sections.
- Update `SOFTWARE-CHECKLIST.md` in the same cycle for completed and newly discovered work.
- Do not mark checklist items complete without evidence in code/config/docs/tests.

## Implementation priorities

When starting from scratch, build in this order unless the task explicitly says otherwise:

1. contracts
2. domain/application core
3. worker protocol
4. mock/replay workers
5. MCP server
6. plugins
7. LangGraph agent
8. COM worker
9. evaluations/hardening

## Codex specialization

Use skills under `.agents/skills` when the task clearly matches a specialized area:

- requirements/traceability -> `requirements-guardian`
- architecture/module boundaries -> `architecture-guardian`
- MCP tool design -> `mcp-toolsmith`
- CATIA capability and plugin taxonomy -> `catia-domain-architect`
- mock/replay work -> `mock-replay-engineer`
- Windows COM implementation -> `windows-com-worker`
- LangGraph orchestration -> `langgraph-orchestrator`
- LangSmith tracing/evals -> `langsmith-evaluator`
- hardening/tests/release -> `quality-hardener`

## Completion bar

A task is not complete until:

- requirements traceability is present,
- architecture impact is addressed,
- checklist impact is addressed,
- tests pass or new tests are added,
- docs remain correct.
