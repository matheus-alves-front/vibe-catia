# Semantic Versioning Policy

## Scope

Applies to versioned app and package artifacts in this monorepo.

## Rules

1. Use SemVer `MAJOR.MINOR.PATCH`.
2. `MAJOR`: backward-incompatible contract changes.
3. `MINOR`: backward-compatible feature additions.
4. `PATCH`: backward-compatible fixes.

## Contract-first constraint

For `packages/contracts`, backward compatibility decisions must be tested before release. Breaking schema changes require MAJOR bump and migration notes.

## Release discipline

1. Version updates must mention impacted requirement IDs.
2. Release notes must list contract-impacting changes explicitly.
