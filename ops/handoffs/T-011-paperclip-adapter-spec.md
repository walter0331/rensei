# T-011 Engineer Handoff

## Implementation Summary
- Added `PAPERCLIP-ADAPTER.md` to define Paperclip as a runtime adapter layered on top of the portable core
- Defined Paperclip responsibilities at three adapter boundaries:
  - runtime packaging adapter
  - bootstrap adapter
  - orchestration adapter
- Explicitly separated what Paperclip may own from what must remain reusable core

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-011-paperclip-adapter-spec.md`
  - `ARCHITECTURE.md`
  - `MIGRATION-PLAN.md`
  - `PIVOT.md`
- Optional:
  - current preset and bootstrap assets as examples of the existing Codex-first path
- Constraints:
  - the spec must treat Paperclip as an adapter, not a foundation
  - the spec must not implement the adapter
  - the spec must not redefine the reusable core

### Outputs
- Required artifact created:
  - `PAPERCLIP-ADAPTER.md`
- Required output properties:
  - identifies Paperclip-specific adapter responsibilities
  - states what remains reusable core
  - defines translation points from core assets into Paperclip runtime behavior
  - preserves the extraction-before-adapter sequence

### Failure Behavior
- If the spec made Paperclip the source of truth for reusable core assets, QA should reject the ticket.
- If the spec required implementing the adapter in the same ticket, QA should reject the ticket.
- If the spec failed to define adapter responsibilities concretely, QA should reject the ticket.

## Files Changed
- `/PAPERCLIP-ADAPTER.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `PAPERCLIP-ADAPTER.md` exists.
- Acceptance criterion 2:
  - Verify the spec identifies Paperclip-specific responsibilities such as packaging, orchestration hooks, scheduling, status, budget, and approval integration.
- Acceptance criterion 3:
  - Verify the spec explicitly states what remains reusable core and should not be absorbed into the Paperclip layer.
- Acceptance criterion 4:
  - Verify the spec does not require implementing or extracting Paperclip support in the same ticket.
- Acceptance criterion 5:
  - Verify the spec preserves the sequence of extracting common pieces before adding Paperclip support.

Sample inputs / reproduction steps:
- Open `PAPERCLIP-ADAPTER.md`.
- Compare it against `ARCHITECTURE.md` and `MIGRATION-PLAN.md`.
- Check whether Paperclip is limited to adapter boundaries and translation points.

Expected outputs:
- One Paperclip adapter spec exists.
- The spec is bounded enough to drive future implementation work.
- The reusable core boundary remains intact.

Edge cases:
- Paperclip is allowed to absorb core skills or role contracts.
- The adapter spec is too vague to drive implementation.
- The spec skips translation points between core artifacts and Paperclip runtime behavior.

Known limitations:
- This ticket specifies the adapter only; it does not create adapter files or code.
- This ticket does not change the current Codex bootstrap path.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a local adapter-specification document.

## Assumptions Log
- Assumed Paperclip's highest-value contribution is orchestration and packaging rather than authorship of the reusable core.
- Assumed the adapter should be removable without breaking the portable core.
