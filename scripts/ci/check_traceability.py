#!/usr/bin/env python3
"""Validate traceability/governance references required by repository policy."""

from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_POLICY_DOCS = [
    "docs/policies/document-ownership.md",
    "docs/policies/semantic-versioning.md",
    "docs/policies/dependency-policy.md",
    "docs/policies/naming-policy.md",
    "docs/policies/contract-evolution.md",
    "docs/policies/logging-format.md",
    "docs/developers/environment-conventions.md",
    "docs/developers/dependency-locking.md",
    "docs/developers/environment-loading.md",
    "docs/developers/python-runtime-bootstrap.md",
    "docs/developers/python-tooling.md",
    "docs/developers/worker-operation-authoring.md",
    "docs/plugins/contributing.md",
]


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"ERROR: {message}")


def load(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def validate_agents() -> None:
    agents = load("AGENTS.md")
    required = [
        "SOFTWARE-REQUIREMENTS.md",
        "SOFTWARE-ARCHITECTURE.md",
        "SOFTWARE-CHECKLIST.md",
        "update",
        "traceability",
    ]
    for token in required:
        assert_true(token in agents, f"AGENTS.md missing token: {token}")


def validate_checklist_refs() -> None:
    checklist = load("SOFTWARE-CHECKLIST.md")
    phases = re.findall(r"^## Phase .*", checklist, flags=re.MULTILINE)
    assert_true(phases, "No checklist phase headers found")

    refs = re.findall(r"^Refs:\s+.*$", checklist, flags=re.MULTILINE)
    assert_true(len(refs) >= len(phases), "Each phase must include a Refs line")

    req_refs = re.findall(r"REQ\s+[0-9]+(\.[0-9]+)?", checklist)
    arch_refs = re.findall(r"ARCH\s+[0-9]+(\.[0-9]+)?", checklist)
    assert_true(req_refs, "Checklist should include REQ references")
    assert_true(arch_refs, "Checklist should include ARCH references")


def validate_policy_docs() -> None:
    missing = [path for path in REQUIRED_POLICY_DOCS if not (ROOT / path).exists()]
    assert_true(not missing, f"Missing required policy docs: {missing}")


def main() -> int:
    validate_agents()
    validate_checklist_refs()
    validate_policy_docs()
    print("OK: traceability and governance references are present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
