# T-012 Engineer Handoff

## Implementation Summary
- Added `CORE-BOUNDARY.md` to define the future physical layout for reusable core, bootstrap, adapter, and generated-state areas
- Mapped current repo paths into proposed future locations
- Documented compatibility constraints so the current bootstrap path can survive the transition

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-012-physical-core-boundary-proposal.md`
  - `ARCHITECTURE.md`
  - `MIGRATION-PLAN.md`
  - current assets under `agents/`, `.codex/skills/`, `ops/templates/`, `presets/`, and `scripts/`
- Optional:
  - current `ops/` history as examples of generated state
- Constraints:
  - the proposal must be path-specific
  - the proposal must not move files yet
  - the proposal must preserve current bootstrap compatibility as a first-class concern

### Outputs
- Required artifact created:
  - `CORE-BOUNDARY.md`
- Required output properties:
  - proposes future locations for runtime docs, roles, skills, templates, presets, bootstrap CLI, and packaging adapters
  - maps current paths to future paths
  - defines transition constraints and compatibility expectations

### Failure Behavior
- If the proposal did not map current paths concretely, QA should reject the ticket.
- If the proposal implied moving files immediately without compatibility constraints, QA should reject the ticket.
- If the proposal introduced Paperclip-specific implementation work, QA should reject the ticket.

## Files Changed
- `/CORE-BOUNDARY.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `CORE-BOUNDARY.md` exists and ties current paths to future paths.
- Acceptance criterion 2:
  - Verify the proposal explicitly covers future locations for runtime docs, roles, skills, and templates.
- Acceptance criterion 3:
  - Verify the proposal defines how the current bootstrap path keeps working during the transition.
- Acceptance criterion 4:
  - Verify the proposal does not move files or introduce Paperclip-specific implementation work.
- Acceptance criterion 5:
  - Verify the path mapping is actionable by inspection alone.

Sample inputs / reproduction steps:
- Open `CORE-BOUNDARY.md`.
- Compare the proposed layout against current assets in `agents/`, `.codex/skills/`, `ops/templates/`, `presets/`, and `scripts/`.
- Check whether the transition constraints protect the current bootstrap path.

Expected outputs:
- One concrete physical boundary proposal exists.
- The proposal can guide the first extraction implementation ticket.
- Compatibility requirements are explicit.

Edge cases:
- A major asset class is not mapped.
- Bootstrap compatibility is implied but not stated.
- Generated history is accidentally proposed as reusable core.

Known limitations:
- This ticket proposes layout only; it does not perform any move.
- Exact compatibility wrapper mechanics remain follow-up implementation work.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a local boundary-proposal document.

## Assumptions Log
- Assumed that clarity of future ownership is more valuable right now than immediate structural change.
- Assumed that preserving bootstrap behavior is the primary migration constraint.
