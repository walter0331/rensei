# T-009 Engineer Handoff

## Implementation Summary
- Added `ARCHITECTURE.md` to define a portable-core architecture for the current Codex-first system
- Split the system into four layers:
  - reusable core
  - runtime adapters
  - presets and bootstrap assets
  - generated project output
- Mapped current repo assets into those layers and defined extension points for adding Paperclip later as an adapter

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-009-portable-core-architecture.md`
  - `PIVOT.md`
  - `CODEX-TEAM.md`
  - current runtime, preset, template, and skill assets
- Optional:
  - current bootstrap CLI implementation
- Constraints:
  - the architecture must preserve the working Codex-first flow
  - the architecture must not implement Paperclip support in this ticket
  - the architecture must stay concrete enough to guide `T-010`

### Outputs
- Required artifact created:
  - `ARCHITECTURE.md`
- Required output properties:
  - explicitly separates reusable core, runtime adapters, presets/bootstrap assets, and generated project output
  - maps current repo assets into those layers
  - defines extension points for future Paperclip support
  - includes non-goals and migration constraints

### Failure Behavior
- If the architecture left core vs adapter boundaries implicit, QA should reject the ticket.
- If the document required Paperclip to become the new foundation, QA should reject the ticket.
- If the document could not guide follow-up extraction planning, QA should reject the ticket.

## Files Changed
- `/ARCHITECTURE.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `ARCHITECTURE.md` exists and explicitly separates reusable core, runtime adapters, presets/bootstrap assets, and generated project output.
- Acceptance criterion 2:
  - Verify the document maps current repo assets into core vs adapter-related layers.
- Acceptance criterion 3:
  - Verify the document defines extension points for future Paperclip support without forcing a core redesign.
- Acceptance criterion 4:
  - Verify the document includes explicit non-goals and migration constraints.
- Acceptance criterion 5:
  - Verify the architecture is concrete enough to drive follow-up extraction planning by inspection alone.

Sample inputs / reproduction steps:
- Open `ARCHITECTURE.md`.
- Compare the layer definitions against current assets in `agents/`, `.codex/skills/`, `ops/templates/`, `presets/`, and `scripts/`.
- Check whether Paperclip is framed as an adapter rather than a foundation.

Expected outputs:
- One architecture artifact exists.
- The artifact gives a clear boundary for reusable core vs adapters.
- The artifact is specific enough to inform `T-010`.

Edge cases:
- Layers are named but current assets are not mapped.
- Paperclip is described too early or too centrally.
- The migration constraints are missing and scope begins to drift toward reorganization.

Known limitations:
- This ticket defines architecture only; it does not move files or implement adapters.
- The current repo layout remains unchanged in this ticket.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a local architecture document.

## Assumptions Log
- Assumed the current Codex-first runtime is the first working implementation of the reusable core model.
- Assumed presets and bootstrap tooling belong outside the core because they select and materialize the core rather than define it.
