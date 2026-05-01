# Vibe CATIA Platform Blueprint

This repository is the operating blueprint for building a production-grade Vibe CATIA Platform:

- complete CATIA MCP platform,
- Windows COM worker,
- Linux-safe mock/replay flows,
- LangChain + LangGraph + LangSmith agent system.

## Source-of-truth docs

- `SOFTWARE-REQUIREMENTS.md`
- `SOFTWARE-ARCHITECTURE.md`
- `SOFTWARE-CHECKLIST.md`

## Codex operation map

- `AGENTS.md`: always-on project rules
- `.codex/config.toml`: multi-agent project configuration
- `.agents/README.md`: maintenance and operation guidance
- `.agents/roles/*.toml`: role boundaries for subagents
- `.agents/skills/*/SKILL.md`: task-specialized skill playbooks
- `.agents/smoke-prompts.md`: smoke prompts for role/skill validation
- `scripts/dev/validate_codex_assets.py`: structural consistency validator
- `docs/operators/codex-trusted-config.md`: trusted-project bootstrap guide
