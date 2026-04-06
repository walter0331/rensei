# T-005 PM Work-Cycle Template

## Owner
PM

## Assignee
platform-engineer

## Goal
Create a reusable PM work-cycle template that standardizes how PM reviews ticket state, routes work, and records closure decisions in the Codex runtime.

## Scope
- Add one reusable markdown PM work-cycle template at `ops/templates/pm-work-cycle-template.md`
- Keep it aligned with the file-based workflow in `CODEX-TEAM.md`
- Make it easy for PM to run one coordination cycle without reconstructing the process from memory
- Do not add scheduling, automation, persistent agents, or external orchestration

## Context Package
- `CODEX-TEAM.md`
- `ops/tickets/T-001-codex-team-pilot.md`
- `ops/tickets/T-002-ticket-template-pack.md`
- `ops/tickets/T-003-engineer-handoff-template.md`
- `ops/tickets/T-004-qa-report-template.md`
- `ops/templates/ticket-template.md`
- `ops/templates/engineer-handoff-template.md`
- `ops/templates/qa-report-template.md`
- Constraint: optimize for one repeatable manual or coordinated PM cycle, not a full scheduler

## Acceptance Criteria
1. The repo contains `ops/templates/pm-work-cycle-template.md`.
2. The template includes fillable sections for cycle goal, open tickets, tickets ready for QA, blocked tickets, closure decisions, and next actions.
3. The template prompts PM to reference concrete artifact paths in `ops/tickets/`, `ops/handoffs/`, and `ops/qa/` rather than vague status notes.
4. The template does not introduce Paperclip-specific, heartbeat-specific, or persistent-agent assumptions.
5. QA can verify the template by file inspection alone without inferring missing structure from other artifacts.

## Definition Of Done
- The template exists at `ops/templates/pm-work-cycle-template.md` and can be used to run a PM coordination cycle in the current Codex runtime
- The ticket is ready for QA once the template file is present and matches the required sections

## Status
closed

## Notes
- This ticket makes PM coordination repeatable the same way the prior tickets made artifacts repeatable.
- The smallest reasonable assumption is that the template should remain lightweight and path-based.
- Engineer handoff created at `ops/handoffs/T-005-pm-work-cycle-template.md`.
- QA sign-off recorded at `ops/qa/T-005-pm-work-cycle-template.md`.
