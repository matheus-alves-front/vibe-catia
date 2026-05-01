# Python Tooling Baseline (Phase 01)

This repository uses root-level tooling configuration in `pyproject.toml` and executable validation scripts in `scripts/ci`.

## Configured tools

- Ruff (`[tool.ruff]`, docstring rules included)
- mypy (`[tool.mypy]`)
- pytest (`[tool.pytest.ini_options]` with project markers)
- pytest-asyncio (configured via pytest ini options)
- coverage (`[tool.coverage.*]` and per-package thresholds)
- pre-commit (`.pre-commit-config.yaml`)

## Optional dependency groups

- `dev`: lint/type/test/tooling dependencies
- `windows-com`: Windows-only COM dependency marker (`pywin32`)

## Version source

Package version comes from `VERSION` via `[tool.setuptools.dynamic]`.

## Task runner targets

Run baseline local checks:

```bash
make check-core
make check-tooling
make test
```

Run bundled validation flows:

```bash
make ci-linux
make ci-windows
```

## Traceability

- Requirements: `REQ 10.2` (`NFR-MNT-*`) and `REQ 10.3` (`NFR-TST-*`)
- Architecture: `ARCH 18` (Code quality rules), `ARCH 16.3` (configuration overlays)
- Checklist: `Phase 01`
