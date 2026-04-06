# T-015 Runtime Docs Core Extraction

## Owner
PM

## Assignee
platform-engineer

## Goal
Perform the first controlled extraction move by relocating the runtime and core documentation slice into the future `core/` layout while preserving the current bootstrap path and repo usability.

## Scope
- Included: create the `core/runtime/` and `core/docs/` directories
- Included: move or normalize the runtime/core documentation assets into those locations
- Included: preserve compatibility for current bootstrap behavior and repo references
- Excluded: moving role assets, skills, templates, presets, or runtime-packaging scripts
- Excluded: implementing any Paperclip-specific adapter code

## Context Package
- `CORE-BOUNDARY.md`
- `ARCHITECTURE.md`
- `MIGRATION-PLAN.md`
- `BOOTSTRAP.md`
- `CODEX-TEAM.md`
- `PIVOT.md`
- `PAPERCLIP-ADAPTER.md`
- Constraint: this must be a narrow extraction step with explicit compatibility handling

## Acceptance Criteria
1. The repo contains `core/runtime/` and `core/docs/` with the expected runtime/core documentation assets moved or normalized into those locations.
2. The current bootstrap behavior still works for the `website` preset after the change.
3. Compatibility is explicit:
   - either wrappers, redirects, or updated references make the new locations usable without silent breakage
4. The change does not move roles, skills, templates, presets, or packaging adapters in the same ticket.
5. QA can verify the extraction by file inspection and one documented local bootstrap path.

## Definition Of Done
- The first physical extraction move is complete for the runtime/docs slice only
- Compatibility expectations are documented in the handoff
- The ticket is ready for QA once bootstrap still works and the moved assets are clear

## Status
closed

## Notes
- Assumptions: runtime/docs is the safest first move because it has no direct preset file-selection burden beyond `CODEX-TEAM.md`.
- Escalations: if preserving compatibility requires touching unrelated asset classes, stop and return to PM.
- Engineer handoff created at `ops/handoffs/T-015-runtime-docs-core-extraction.md`.
- QA sign-off recorded at `ops/qa/T-015-runtime-docs-core-extraction.md`.
