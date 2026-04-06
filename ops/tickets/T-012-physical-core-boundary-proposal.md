# T-012 Physical Core Boundary Proposal

## Owner
PM

## Assignee
platform-engineer

## Goal
Define the concrete on-disk `core/` boundary and migration shape for reusable assets without yet performing the repo move.

## Scope
- Included: propose the physical directory layout for reusable core assets
- Included: map current assets into the proposed future paths
- Included: define any compatibility-shim or transitional requirements needed to keep the current Codex bootstrap working
- Excluded: moving files into the new layout
- Excluded: implementing Paperclip-specific adapter code

## Context Package
- `ARCHITECTURE.md`
- `MIGRATION-PLAN.md`
- current assets under `agents/`, `.codex/skills/`, `ops/templates/`, `presets/`, and `scripts/`
- Constraint: optimize for a layout that is highly customizable, easy to maintain, and minimizes migration risk

## Acceptance Criteria
1. The repo contains a concrete physical core-boundary proposal tied to current and future paths.
2. The proposal explicitly covers future locations for runtime docs, roles, skills, and templates.
3. The proposal defines how the current bootstrap path keeps working during the transition.
4. The proposal does not move files or introduce Paperclip-specific implementation work.
5. QA can verify the proposal by file inspection and determine whether the path mapping is actionable.

## Definition Of Done
- A physical core-boundary proposal exists and is specific enough to drive the first extraction implementation ticket
- Transition constraints are explicit
- The ticket is ready for QA once current-to-future path mapping is documented

## Status
closed

## Notes
- Assumptions: the first extraction implementation should follow an agreed physical layout rather than inventing one ad hoc.
- Escalations: if the proposed layout would break the current bootstrap without a compatibility phase, return to PM.
- Engineer handoff created at `ops/handoffs/T-012-physical-core-boundary-proposal.md`.
- QA sign-off recorded at `ops/qa/T-012-physical-core-boundary-proposal.md`.
