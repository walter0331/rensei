# T-010 Engineer Handoff

## Implementation Summary
- Added `MIGRATION-PLAN.md` as a concrete extraction plan tied to current repo paths
- Bucketed current assets into:
  - keep in place as reusable core
  - keep in place as generated project state
  - normalize before any move
  - move later into clearer core boundaries
  - defer to future adapter phase
- Defined a low-risk migration order that keeps the current Codex bootstrap working and prevents Paperclip work from mixing with reusable-core extraction

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-010-core-asset-extraction-plan.md`
  - `ARCHITECTURE.md`
  - current repo paths under `agents/`, `.codex/skills/`, `ops/`, `presets/`, and `scripts/`
- Optional:
  - current ticket history as examples of generated project state
- Constraints:
  - the plan must reference current repo paths directly
  - the plan must preserve the working Codex bootstrap during migration
  - the plan must not add Paperclip implementation work

### Outputs
- Required artifact created:
  - `MIGRATION-PLAN.md`
- Required output properties:
  - ties current files to concrete extraction buckets
  - defines what stays, what moves later, and what waits for adapter work
  - sequences extraction before Paperclip support

### Failure Behavior
- If the plan did not reference current repo paths directly, QA should reject the ticket.
- If the plan mixed core extraction with Paperclip implementation, QA should reject the ticket.
- If the plan required breaking the current Codex bootstrap without a compatibility phase, QA should reject the ticket.

## Files Changed
- `/MIGRATION-PLAN.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `MIGRATION-PLAN.md` exists and references current repo paths directly.
- Acceptance criterion 2:
  - Verify the plan identifies what stays where for now, what moves later, and what waits for the adapter phase.
- Acceptance criterion 3:
  - Verify the plan defines a migration order that preserves the current Codex bootstrap workflow.
- Acceptance criterion 4:
  - Verify the plan explicitly keeps reusable extraction separate from Paperclip implementation.
- Acceptance criterion 5:
  - Verify each major step has a clear target and non-goal by inspection alone.

Sample inputs / reproduction steps:
- Open `MIGRATION-PLAN.md`.
- Compare the listed paths and buckets against the current repo tree.
- Check whether `presets/`, `scripts/`, `.codex/skills/`, `agents/`, `ops/templates/`, and `ops` history are classified clearly.

Expected outputs:
- One migration plan exists.
- The plan is path-specific rather than abstract.
- The plan sequences extraction before Paperclip support.

Edge cases:
- A current path is left unclassified.
- The plan proposes moving files immediately without a stabilized boundary.
- Generated project history is treated as reusable source.

Known limitations:
- This ticket plans extraction only; it does not reorganize the repo.
- The exact future directory layout is still a follow-up implementation concern.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a local migration-planning document.

## Assumptions Log
- Assumed the safest first step is ownership clarification rather than immediate movement.
- Assumed the current Codex bootstrap path should remain the live compatibility baseline during extraction.
