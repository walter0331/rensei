# T-015 Engineer Handoff

## Implementation Summary
- Created the first physical extraction slice under:
  - `core/runtime/`
  - `core/docs/`
- Copied the runtime/core documentation assets into those new locations:
  - `core/runtime/CODEX-TEAM.md`
  - `core/docs/ARCHITECTURE.md`
  - `core/docs/MIGRATION-PLAN.md`
  - `core/docs/PAPERCLIP-ADAPTER.md`
  - `core/docs/PIVOT.md`
- Preserved the current root-level copies so the existing bootstrap path and repo references continue to work during transition

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-015-runtime-docs-core-extraction.md`
  - current root runtime/core docs
  - `scripts/rensei-init.sh`
  - `presets/website.toml`
- Optional:
  - current bootstrap verification flow from prior tickets
- Constraints:
  - runtime/docs slice only
  - no role, skill, template, preset, or packaging-adapter move in this ticket
  - current website bootstrap must remain working

### Outputs
- Required artifacts created:
  - `core/runtime/CODEX-TEAM.md`
  - `core/docs/ARCHITECTURE.md`
  - `core/docs/MIGRATION-PLAN.md`
  - `core/docs/PAPERCLIP-ADAPTER.md`
  - `core/docs/PIVOT.md`
- Required output properties:
  - the runtime/docs slice now exists physically under `core/`
  - current root docs remain available as compatibility copies
  - the current bootstrap still produces a target with `CODEX-TEAM.md` at the project root

### Failure Behavior
- If the `core/` runtime/docs slice were incomplete, QA should reject the ticket.
- If bootstrap behavior broke after the extraction, QA should reject the ticket.
- If the ticket moved unrelated asset classes, QA should reject the ticket.

## Files Changed
- `/core/runtime/CODEX-TEAM.md`
- `/core/docs/ARCHITECTURE.md`
- `/core/docs/MIGRATION-PLAN.md`
- `/core/docs/PAPERCLIP-ADAPTER.md`
- `/core/docs/PIVOT.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `core/runtime/` and `core/docs/` exist with the expected documentation files.
- Acceptance criterion 2:
  - Run `bash scripts/rensei-init.sh init website tmp/rensei-website-bootstrap`.
  - Verify bootstrap still succeeds for the `website` preset.
- Acceptance criterion 3:
  - Verify compatibility remains explicit:
    - root-level docs still exist
    - bootstrapped target still receives `CODEX-TEAM.md` at project root
- Acceptance criterion 4:
  - Verify no roles, skills, templates, presets, or packaging adapters were moved in this ticket.
- Acceptance criterion 5:
  - Verify the extraction is reviewable by file inspection and one documented local bootstrap path.

Sample inputs / reproduction steps:
- Inspect `core/runtime/` and `core/docs/`.
- Run:
  - `bash scripts/rensei-init.sh init website tmp/rensei-website-bootstrap`
- Inspect the resulting target tree.

Expected outputs:
- The first physical extraction exists under `core/`.
- The current website bootstrap still works.
- No unrelated asset class moved.

Edge cases:
- `core/` slice created but one required doc omitted.
- bootstrap still runs but no longer installs `CODEX-TEAM.md` correctly.
- extraction quietly broadens into roles, skills, templates, or presets.

Known limitations:
- Root docs are still retained as compatibility copies, so source-of-truth consolidation is not complete yet.
- This ticket does not update all repo references to point at the future `core/` paths.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a narrow file-structure extraction plus compatibility preservation.

## Assumptions Log
- Assumed compatibility copies are the safest first-step strategy for runtime/docs extraction.
- Assumed delaying reference rewrites is acceptable in the first controlled move as long as the physical `core/` slice is real.
