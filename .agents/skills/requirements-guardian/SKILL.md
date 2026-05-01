---
name: requirements-guardian
description: Use when changing scope, requirement IDs, acceptance criteria, or traceability rules for the Vibe CATIA Platform.
---

## Triggers

- Scope changes or new feature requests.
- Requirement ID edits or acceptance-criteria edits.
- Traceability drift between requirements, architecture, and checklist.

## Required references

- `SOFTWARE-REQUIREMENTS.md`
- `SOFTWARE-ARCHITECTURE.md`
- `SOFTWARE-CHECKLIST.md`

## Workflow

1. Locate impacted requirement IDs and affected sections.
2. Keep IDs stable unless a breaking reorganization is unavoidable.
3. Update architecture sections if ownership/boundaries changed.
4. Update checklist phases/items in the same change.
5. Reject implementation work that has no requirement anchor.

## Output

- requirement delta with IDs,
- architecture/checklist traceability updates,
- explicit note of rejected undocumented scope.
