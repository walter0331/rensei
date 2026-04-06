# T-004 QA Report Template

## Owner
PM

## Assignee
platform-engineer

## Goal
Create a reusable QA report template that standardizes sign-off and rejection reporting.

## Scope
- Add one reusable markdown QA report template at `ops/templates/qa-report-template.md`
- Include the required sections from `CODEX-TEAM.md`
- Make the report easy to fill out during verification
- Do not add execution scheduling or external orchestration

## Context Package
- `CODEX-TEAM.md`
- `ops/qa/T-001-codex-team-pilot.md`
- `ops/handoffs/T-001-codex-team-pilot.md`
- `.codex/skills/acceptance-criteria-test/SKILL.md`
- `.codex/skills/rejection-report/SKILL.md`
- Constraint: the template should support both sign-off and rejection outcomes cleanly

## Acceptance Criteria
1. The repo contains `ops/templates/qa-report-template.md`.
2. The template includes the required QA sections from `CODEX-TEAM.md`:
   - outcome
   - acceptance criteria results
   - contract verification
   - edge cases tested
   - findings
   - decision
3. The template supports both sign-off and rejection without changing its structure and makes space for evidence under each acceptance criterion.
4. The template does not introduce Paperclip-specific or heartbeat-specific assumptions.
5. QA can verify the template by file inspection alone without inferring required sections from prior reports.

## Definition Of Done
- The template exists at `ops/templates/qa-report-template.md` and can be used to write future QA reports without reconstructing the format
- The ticket is ready for QA once the template file is present and matches the required sections

## Status
closed

## Notes
- This ticket closes the loop by making QA reporting repeatable.
- The smallest reasonable assumption is that the template should be short enough for routine ticket work.
- Engineer handoff created at `ops/handoffs/T-004-qa-report-template.md`.
- QA sign-off recorded at `ops/qa/T-004-qa-report-template.md`.
