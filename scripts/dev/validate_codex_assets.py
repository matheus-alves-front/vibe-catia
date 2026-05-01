#!/usr/bin/env python3
"""Validate Codex project assets alignment for this repository."""

from __future__ import annotations

from pathlib import Path
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT / ".codex" / "config.toml"
AGENTS_PATH = ROOT / "AGENTS.md"
ROLES_DIR = ROOT / ".agents" / "roles"
SKILLS_DIR = ROOT / ".agents" / "skills"

EXPECTED_AGENTS = {
    "planner": "planner.toml",
    "catia_architect": "catia-architect.toml",
    "mcp_toolsmith": "mcp-toolsmith.toml",
    "com_worker": "com-worker.toml",
    "langgraph_engineer": "langgraph-engineer.toml",
    "qa_auditor": "qa-auditor.toml",
}

EXPECTED_SKILLS = {
    "requirements-guardian",
    "architecture-guardian",
    "mcp-toolsmith",
    "catia-domain-architect",
    "mock-replay-engineer",
    "windows-com-worker",
    "langgraph-orchestrator",
    "langsmith-evaluator",
    "quality-hardener",
}

ROLE_REQUIRED_KEYS = {"model_reasoning_effort", "sandbox_mode", "developer_instructions"}


def read_toml(path: Path) -> dict:
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"Missing TOML file: {path}")
    except tomllib.TOMLDecodeError as exc:
        fail(f"Invalid TOML syntax in {path}: {exc}")


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def validate_config() -> None:
    config = read_toml(CONFIG_PATH)

    features = config.get("features", {})
    assert_true(features.get("multi_agent") is True, "Expected [features].multi_agent = true")

    agents = config.get("agents", {})
    assert_true(isinstance(agents, dict), "Missing [agents] section")

    for agent_name, role_file in EXPECTED_AGENTS.items():
        block = agents.get(agent_name)
        assert_true(isinstance(block, dict), f"Missing [agents.{agent_name}] block")
        config_file = block.get("config_file")
        expected_path = f".agents/roles/{role_file}"
        assert_true(
            config_file == expected_path,
            f"[agents.{agent_name}] config_file mismatch: expected {expected_path}, got {config_file}",
        )
        assert_true(
            (ROOT / config_file).exists(),
            f"Role file referenced by [agents.{agent_name}] does not exist: {config_file}",
        )


def validate_roles() -> None:
    for role_file in EXPECTED_AGENTS.values():
        path = ROLES_DIR / role_file
        role = read_toml(path)
        missing = ROLE_REQUIRED_KEYS.difference(role.keys())
        assert_true(not missing, f"Role file missing required keys {sorted(missing)}: {path}")


def parse_front_matter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    assert_true(len(lines) >= 3, f"Skill file too short: {path}")
    assert_true(lines[0].strip() == "---", f"Skill must start with YAML front matter delimiter: {path}")

    try:
        end_idx = lines.index("---", 1)
    except ValueError as exc:
        raise AssertionError(f"Missing closing front matter delimiter in {path}") from exc

    metadata: dict[str, str] = {}
    for raw in lines[1:end_idx]:
        if not raw.strip():
            continue
        assert_true(":" in raw, f"Invalid metadata line in {path}: {raw}")
        key, value = raw.split(":", 1)
        metadata[key.strip()] = value.strip()

    return metadata


def validate_skills() -> None:
    discovered = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    missing = EXPECTED_SKILLS.difference(discovered)
    extra = discovered.difference(EXPECTED_SKILLS)

    assert_true(not missing, f"Missing expected skill directories: {sorted(missing)}")
    assert_true(not extra, f"Unexpected extra skill directories: {sorted(extra)}")

    for skill_name in sorted(EXPECTED_SKILLS):
        path = SKILLS_DIR / skill_name / "SKILL.md"
        assert_true(path.exists(), f"Missing SKILL.md for {skill_name}")
        metadata = parse_front_matter(path)
        assert_true(metadata.get("name") == skill_name, f"Front matter name mismatch in {path}")
        assert_true("description" in metadata and metadata["description"], f"Missing description in {path}")


def validate_agents_doc() -> None:
    text = AGENTS_PATH.read_text(encoding="utf-8")
    required_refs = [
        "SOFTWARE-REQUIREMENTS.md",
        "SOFTWARE-ARCHITECTURE.md",
        "SOFTWARE-CHECKLIST.md",
        ".agents/skills",
    ]
    for ref in required_refs:
        assert_true(ref in text, f"AGENTS.md is missing required reference: {ref}")


def main() -> None:
    validate_config()
    validate_roles()
    validate_skills()
    validate_agents_doc()
    print("OK: Codex role/skill/config assets are structurally aligned.")


if __name__ == "__main__":
    main()
