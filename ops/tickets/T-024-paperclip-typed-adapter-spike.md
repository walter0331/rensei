# T-024 Paperclip Typed Adapter Spike

## Owner
PM

## Assignee
platform-engineer

## Goal
Evaluate the best typed implementation path for `adapters/paperclip/` so the refactor can proceed from evidence instead of intuition.

## Scope
- Included: compare Python-first and TypeScript-first adapter paths
- Included: evaluate impact on role metadata, serialization, validation, orchestration, and contributor ergonomics
- Included: recommend a staged migration path for the current adapter layer
- Excluded: full implementation rewrite
- Excluded: changing current generated outputs in this ticket

## Context Package
- `PAPERCLIP-REFACTOR-PLAN.md`
- `ops/tickets/T-022-paperclip-adapter-retrospective.md`
- `research/R-001.md`
- `code_review.md`
- `code_review_advice.md`
- `adapters/paperclip/`
- `scripts/rensei-init.sh`

## Acceptance Criteria
1. The repo contains a typed-adapter spike document for the Paperclip layer.
2. The spike compares Python-first and TypeScript-first approaches against the current adapter needs.
3. The spike recommends one target direction and explains why it fits Rensei better than the alternative.
4. The spike proposes a staged migration path that preserves current outputs during transition.
5. QA can verify the result by file inspection alone.

## Definition Of Done
- The comparison is documented
- A target direction is recommended
- The next refactor tickets can use this spike as their decision gate

## Status
closed

## Notes
- This is a decision spike, not an implementation rewrite.
- The recommendation should consider both local bootstrap constraints and long-term adapter maintainability.
