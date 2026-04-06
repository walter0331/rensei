# T-011 Paperclip Adapter Spec

## Owner
PM

## Assignee
platform-engineer

## Goal
Specify how Paperclip support should plug into the portable core as an adapter layer after shared pieces have been extracted.

## Scope
- Included: define the Paperclip-specific adapter responsibilities, boundaries, and integration points
- Included: identify what Paperclip should own versus what remains part of the reusable core
- Excluded: implementing the Paperclip adapter
- Excluded: changing the reusable core architecture in this ticket

## Context Package
- `ops/tickets/T-009-portable-core-architecture.md`
- `ops/tickets/T-010-core-asset-extraction-plan.md`
- future Engineer handoffs for `T-009` and `T-010`
- `PIVOT.md`
- Constraint: Paperclip support must be framed as a runtime adapter layer, not as the new foundation

## Acceptance Criteria
1. The repo contains a Paperclip adapter spec or equivalent artifact.
2. The spec identifies adapter responsibilities such as orchestration hooks, runtime assumptions, and bootstrap or packaging deltas that are Paperclip-specific.
3. The spec explicitly states what should remain reusable core and should not be absorbed into the Paperclip layer.
4. The spec does not require extracting or implementing Paperclip support in the same ticket.
5. QA can verify by inspection that the spec preserves the “extract common pieces first, then add Paperclip support” sequence.

## Definition Of Done
- A Paperclip adapter spec exists and is bounded enough to drive later implementation work
- The reusable core boundary remains intact
- The ticket is ready for QA once the adapter responsibilities and non-goals are explicit

## Status
closed

## Notes
- Assumptions: Paperclip belongs in a runtime adapter layer because the current Codex-first assets are already the proven base.
- Escalations: if Paperclip support would force core redesign, capture that as architecture feedback rather than hiding it in adapter scope.
- Engineer handoff created at `ops/handoffs/T-011-paperclip-adapter-spec.md`.
- QA sign-off recorded at `ops/qa/T-011-paperclip-adapter-spec.md`.
