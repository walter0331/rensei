# T-002 Ticket Template Pack

## Owner
PM

## Assignee
platform-engineer

## Goal
Create a reusable ticket template that PM can use to write consistent Codex-native tickets.

## Scope
- Add one reusable markdown ticket template at `ops/templates/ticket-template.md`
- Include the required sections from `CODEX-TEAM.md`
- Keep the template concise and easy to copy
- Do not add scheduling, automation, or orchestration behavior

## Context Package
- `CODEX-TEAM.md`
- `ops/tickets/T-001-codex-team-pilot.md`
- `ops/handoffs/T-001-codex-team-pilot.md`
- `ops/qa/T-001-codex-team-pilot.md`
- Constraint: the template must fit the same file-based workflow we already piloted

## Acceptance Criteria
1. The repo contains `ops/templates/ticket-template.md`.
2. The template includes the required ticket sections from `CODEX-TEAM.md`:
   - title
   - owner
   - assignee
   - goal
   - scope
   - context package
   - acceptance criteria
   - definition of done
   - status
   - notes
3. The template uses placeholder text or comments that make each section directly fillable by PM without extra explanation.
4. The template does not introduce Paperclip-specific or heartbeat-specific assumptions.
5. QA can verify the template by file inspection alone without inferring missing structure from other artifacts.

## Definition Of Done
- The template exists at `ops/templates/ticket-template.md` and can be used to draft future tickets without reconstructing the format
- The ticket is ready for QA once the template file is present and matches the required sections

## Status
closed

## Notes
- This ticket is meant to reduce PM overhead for the next batch of work.
- The smallest reasonable assumption is that the template should be markdown-first and easy to copy.
- Engineer handoff created at `ops/handoffs/T-002-ticket-template-pack.md`.
- QA sign-off recorded at `ops/qa/T-002-ticket-template-pack.md`.
