# Dependency Policy

## Goals

Separate runtime dependencies from development-only dependencies and isolate Windows-only requirements.

## Runtime rules

1. Runtime dependencies must be minimal and justified by package responsibility.
2. Windows-only COM dependencies belong only to Windows worker surfaces.
3. Linux-safe packages must not import Windows-only modules.

## Development rules

1. Linting, typing, testing, and documentation tools are development-only dependencies.
2. CI checks must run Linux-safe validation without Windows COM requirements.

## Review gate

Dependency additions must state:

- package/app owner,
- runtime vs dev classification,
- platform scope (`linux-safe` or `windows-only`).
