#!/usr/bin/env python3
"""Validate repository structure against SOFTWARE-ARCHITECTURE.md section 4."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_PATHS = [
    "AGENTS.md",
    "SOFTWARE-REQUIREMENTS.md",
    "SOFTWARE-ARCHITECTURE.md",
    "SOFTWARE-CHECKLIST.md",
    "README.md",
    "pyproject.toml",
    ".gitignore",
    ".env.example",
    ".codex/config.toml",
    ".agents/README.md",
    ".agents/roles/planner.toml",
    ".agents/roles/catia-architect.toml",
    ".agents/roles/mcp-toolsmith.toml",
    ".agents/roles/com-worker.toml",
    ".agents/roles/langgraph-engineer.toml",
    ".agents/roles/qa-auditor.toml",
    ".agents/skills/requirements-guardian/SKILL.md",
    ".agents/skills/architecture-guardian/SKILL.md",
    ".agents/skills/mcp-toolsmith/SKILL.md",
    ".agents/skills/windows-com-worker/SKILL.md",
    ".agents/skills/mock-replay-engineer/SKILL.md",
    ".agents/skills/catia-domain-architect/SKILL.md",
    ".agents/skills/langgraph-orchestrator/SKILL.md",
    ".agents/skills/langsmith-evaluator/SKILL.md",
    ".agents/skills/quality-hardener/SKILL.md",
    "apps/mcp_server/pyproject.toml",
    "apps/mcp_server/src/vibe_catia_mcp_server/__init__.py",
    "apps/agent_service/pyproject.toml",
    "apps/agent_service/src/vibe_catia_agent_service/__init__.py",
    "apps/operator_cli/pyproject.toml",
    "apps/operator_cli/src/vibe_catia_operator_cli/__init__.py",
    "packages/contracts/src/vibe_catia_contracts/__init__.py",
    "packages/domain/src/vibe_catia_domain/__init__.py",
    "packages/application/src/vibe_catia_application/__init__.py",
    "packages/plugin_sdk/src/vibe_catia_plugin_sdk/__init__.py",
    "packages/mcp_toolkit/src/vibe_catia_mcp_toolkit/__init__.py",
    "packages/worker_protocol/src/vibe_catia_worker_protocol/__init__.py",
    "packages/worker_mock/src/vibe_catia_worker_mock/__init__.py",
    "packages/worker_replay/src/vibe_catia_worker_replay/__init__.py",
    "packages/worker_com/src/vibe_catia_worker_com/__init__.py",
    "packages/worker_macros/src/vibe_catia_worker_macros/__init__.py",
    "packages/capability_registry/src/vibe_catia_capability_registry/__init__.py",
    "packages/artifact_store/src/vibe_catia_artifact_store/__init__.py",
    "packages/job_runtime/src/vibe_catia_job_runtime/__init__.py",
    "packages/policy_engine/src/vibe_catia_policy_engine/__init__.py",
    "packages/agent_graph/src/vibe_catia_agent_graph/__init__.py",
    "packages/agent_memory/src/vibe_catia_agent_memory/__init__.py",
    "packages/agent_eval/src/vibe_catia_agent_eval/__init__.py",
    "packages/observability/src/vibe_catia_observability/__init__.py",
    "packages/testing_support/src/vibe_catia_testing_support/__init__.py",
    "plugins/catia_core",
    "plugins/catia_product",
    "plugins/catia_part",
    "plugins/catia_drafting",
    "plugins/catia_measurement",
    "plugins/catia_export",
    "plugins/catia_macro_bridge",
    "plugins/standards_qa",
    "plugins/client_overrides",
    "fixtures/mock",
    "fixtures/replay",
    "fixtures/capability_profiles",
    "fixtures/evals",
    "scripts/dev",
    "scripts/ci",
    "scripts/release",
    "scripts/windows",
    "tests/unit",
    "tests/contract",
    "tests/integration",
    "tests/replay",
    "tests/agent",
    "tests/e2e",
    "docs/operators",
    "docs/developers",
    "docs/plugins",
    "docs/policies",
    "docs/runbooks",
]


def main() -> int:
    missing = [path for path in REQUIRED_PATHS if not (ROOT / path).exists()]
    if missing:
        for path in missing:
            print(f"MISSING: {path}")
        return 1

    lock_exists = (ROOT / "uv.lock").exists()
    strategy_exists = (ROOT / "docs/developers/dependency-locking.md").exists()
    if not (lock_exists or strategy_exists):
        print("MISSING: uv.lock or docs/developers/dependency-locking.md")
        return 1

    mode = "uv.lock" if lock_exists else "documented lock strategy"
    print(f"OK: repository structure matches required ARCH 4 paths ({mode}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
