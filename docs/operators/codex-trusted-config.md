# Codex Trusted Project Config — Operator Guide

## Purpose

Run Codex in this repository with project-scoped guidance, multi-agent roles, and project skills enabled.

## Files that must stay aligned

- `AGENTS.md`
- `.codex/config.toml`
- `.agents/roles/*.toml`
- `.agents/skills/*/SKILL.md`
- `.agents/README.md`

## Bootstrap checklist

1. Open the repository root in Codex.
2. Ensure project trust is enabled so `.codex/config.toml` is applied.
3. Confirm `multi_agent` is enabled and the six agents load from `.codex/config.toml`.
4. Confirm skills are discovered from `.agents/skills`.
5. Run structural validation:
   ```bash
   python3 scripts/dev/validate_codex_assets.py
   ```

## Operational discipline

1. Start each meaningful task by consulting:
   - `SOFTWARE-REQUIREMENTS.md`
   - `SOFTWARE-ARCHITECTURE.md`
   - `SOFTWARE-CHECKLIST.md`
2. Use specialist skills only when task scope matches skill triggers.
3. Keep role responsibilities narrow; avoid generic catch-all role behavior.
4. Update docs + checklist in the same cycle when behavior or structure changes.

## Smoke validation

Use prompt set:

- `.agents/smoke-prompts.md`

Run a quick sample for each role and at least one prompt per modified skill.
