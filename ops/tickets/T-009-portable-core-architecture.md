# T-009 Portable Core Architecture

## Owner
PM

## Assignee
platform-engineer

## Goal
Design a portable, highly customizable architecture for the agent system that cleanly separates reusable core components from runtime-specific adapters such as Paperclip support.

## Scope
- Included: define the top-level architecture for reusable core, runtime adapters, presets, and bootstrap flows
- Included: document extension points so new runtimes can be added without rewriting the core
- Included: optimize for clarity, maintainability, and future customization
- Excluded: implementing Paperclip support itself
- Excluded: rewriting all existing files into the new structure in this ticket

## Context Package
- `PIVOT.md`
- `CODEX-TEAM.md`
- `presets/website.toml`
- `scripts/rensei-init.sh`
- `.codex/skills/`
- `agents/`
- Constraint: architecture should preserve the Codex-first workflow while making runtime adapters a second layer

## Acceptance Criteria
1. The repo contains a clear architecture document or equivalent artifact that separates:
   - reusable core
   - runtime adapters
   - presets/bootstrap assets
   - project-level generated output
2. The architecture identifies which current assets belong in the reusable core and which should become runtime-specific adapters.
3. The architecture defines extension points for adding Paperclip support later without forcing a redesign of the core.
4. The architecture includes explicit non-goals and migration constraints so Engineer does not silently broaden scope.
5. QA can verify the architecture by file inspection alone and determine whether the separation is concrete rather than aspirational.

## Definition Of Done
- A portable-core architecture artifact exists and is specific enough to guide follow-up implementation tickets
- The core vs adapter boundary is explicit
- The ticket is ready for QA once the artifact and its migration boundaries are documented

## Status
closed

## Notes
- Assumptions: the current Codex runtime, skills, templates, and presets form the first version of the reusable core.
- Escalations: if the architecture implies a disruptive repo reorg, capture that as follow-up work rather than performing it here.
- Engineer handoff created at `ops/handoffs/T-009-portable-core-architecture.md`.
- QA sign-off recorded at `ops/qa/T-009-portable-core-architecture.md`.
