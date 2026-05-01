# Environment Naming Conventions

## Prefix

All project environment variables use `VIBE_CATIA_` prefix.

## Naming pattern

- Use upper snake case.
- Names should be explicit and domain-scoped.
- Example: `VIBE_CATIA_ARTIFACT_ROOT`.

## Secret handling

- Secrets must come from environment or external secret manager.
- Never commit secrets to repository files.
