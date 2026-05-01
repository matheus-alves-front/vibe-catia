# Environment Loading Pattern

The configured overlay precedence follows `SOFTWARE-ARCHITECTURE.md` section 16.3:

1. process environment variables
2. deployment file overrides
3. repository defaults
4. package defaults

Implementation helper:

- `scripts/dev/environment_loader.py`

Configuration source:

- `[tool.vibe_catia.environment]` in `pyproject.toml`
- `.env.example`

Quick check:

```bash
python3 scripts/dev/environment_loader.py
```
