# T-010 Core Asset Extraction Plan

## Owner
PM

## Assignee
platform-engineer

## Goal
Define the extraction plan for turning the current Codex-first runtime into reusable core assets that can support multiple runtimes, including Paperclip later.

## Scope
- Included: map current files into extraction buckets such as core runtime, core skills, presets, bootstrap tooling, and adapter-specific future work
- Included: identify the lowest-risk migration order
- Excluded: implementing the extraction itself
- Excluded: adding Paperclip-specific files in this ticket

## Context Package
- `ops/tickets/T-009-portable-core-architecture.md`
- future Engineer handoff for `T-009`
- `CODEX-TEAM.md`
- `.codex/skills/`
- `presets/`
- `scripts/rensei-init.sh`
- Constraint: extraction should preserve working behavior while reducing future duplication

## Acceptance Criteria
1. The repo contains a concrete extraction or migration plan tied to current paths in this repo.
2. The plan identifies which files stay where for now, which should move into reusable core boundaries, and which should wait for a Paperclip adapter phase.
3. The plan defines an implementation order that minimizes breakage to the current Codex bootstrap workflow.
4. The plan explicitly avoids mixing “extract common pieces” with “add Paperclip support” in the same step.
5. QA can verify the plan by file inspection and by checking whether each step has a clear target and non-goal.

## Definition Of Done
- A migration plan exists that is concrete enough to drive the next implementation tickets
- The sequence makes reusable extraction happen before Paperclip-specific work
- The ticket is ready for QA once the plan references current repo assets directly

## Status
closed

## Notes
- Assumptions: extraction planning should happen after the architecture boundary is defined, not before.
- Escalations: if the migration plan depends on unresolved architecture choices, return to PM rather than inventing them.
- Engineer handoff created at `ops/handoffs/T-010-core-asset-extraction-plan.md`.
- QA sign-off recorded at `ops/qa/T-010-core-asset-extraction-plan.md`.
