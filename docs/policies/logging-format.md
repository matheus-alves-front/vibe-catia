# Structured Logging Format Policy

## Formatter baseline

- Formatter type: JSON
- Canonical formatter implementation:
  - `packages/observability/src/vibe_catia_observability/structured_logging.py`

## Required fields

Every structured log event must include:

- `timestamp`
- `level`
- `logger`
- `message`
- `correlation_id`

## Configuration source

- `[tool.vibe_catia.logging]` in `pyproject.toml`

## Validation

- `python3 scripts/ci/check_python_tooling.py`
