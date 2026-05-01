# Naming Policy

## Package naming

- Python package namespace: `vibe_catia_*`.
- Repository package directories use `snake_case`.

## Plugin naming

- Plugin directories under `plugins/` use `snake_case` domain names.
- Client-specific overrides remain under `plugins/client_overrides`.

## Tool naming

- MCP tool names use dotted domain pattern: `<domain>.<action>[.<variant>]`.
- Domain names align with requirements tool groups (`environment`, `session`, `document`, etc.).

## Fixture naming

- Fixture file names must include scenario intent and variant (for example: `broken_links_r24.json`).
- Replay fixtures include contract version metadata.

## Artifact naming

- Artifact names must include correlation/job identifiers and artifact class.
- Backup artifacts must be deterministic and traceable to source input.
