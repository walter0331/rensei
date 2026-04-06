# T-003 Engineer Handoff Template

## Owner
PM

## Assignee
platform-engineer

## Goal
Create a reusable engineer handoff template that standardizes what PM sends to QA after implementation.

## Scope
- Add one reusable markdown handoff template at `ops/templates/engineer-handoff-template.md`
- Include the required sections from `CODEX-TEAM.md`
- Make the handoff easy for QA to verify without re-reading the whole repo
- Do not add execution scheduling or cross-agent orchestration

## Context Package
- `CODEX-TEAM.md`
- `ops/handoffs/T-001-codex-team-pilot.md`
- `ops/qa/T-001-codex-team-pilot.md`
- `.codex/skills/interface-contract-design/SKILL.md`
- `.codex/skills/test-surface-handoff/SKILL.md`
- Constraint: the template should preserve the engineer-to-QA contract we already used successfully

## Acceptance Criteria
1. The repo contains `ops/templates/engineer-handoff-template.md`.
2. The template includes the required handoff sections from `CODEX-TEAM.md`:
   - implementation summary
   - interface contract
   - files changed
   - test surface
   - token budget note
   - assumptions log
3. The template prompts the engineer to provide sample inputs, expected outputs, edge cases, and known limitations inside the test surface section.
4. The template does not introduce Paperclip-specific or heartbeat-specific assumptions.
5. QA can verify the template by file inspection alone without reconstructing what belongs in the handoff from `CODEX-TEAM.md`.

## Definition Of Done
- The template exists at `ops/templates/engineer-handoff-template.md` and can be used to prepare future QA handoffs without rebuilding the structure
- The ticket is ready for QA once the template file is present and matches the required sections

## Status
closed

## Notes
- This ticket exists to make the engineer handoff repeatable instead of ad hoc.
- The smallest reasonable assumption is that the template should be compact enough for routine use.
- Engineer handoff created at `ops/handoffs/T-003-engineer-handoff-template.md`.
- QA sign-off recorded at `ops/qa/T-003-engineer-handoff-template.md`.
