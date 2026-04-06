# T-001 Codex Team Pilot

## Owner
PM

## Assignee
platform-engineer

## Goal
Create the minimum Engineer and QA skills needed to complete one Codex-native PM -> Engineer -> QA cycle.

## Scope
- Add `interface-contract-design`, `test-surface-handoff`, `acceptance-criteria-test`, and `rejection-report` under `.codex/skills/`
- Keep each skill concise and aligned with the artifact contracts in `CODEX-TEAM.md`
- Do not add automation, scheduling, or external orchestration

## Context Package
- `CODEX-TEAM.md`
- `.codex/skills/ticket-breakdown/SKILL.md`
- `.codex/skills/context-package/SKILL.md`
- `.codex/skills/qa-gate/SKILL.md`
- `agents/platform-engineer/skills-to-create.md`
- `agents/qa/skills-to-create.md`
- Constraint: optimize for one real pilot loop, not a full platform

## Acceptance Criteria
1. The repo contains `.codex/skills/interface-contract-design/SKILL.md` and `.codex/skills/test-surface-handoff/SKILL.md`.
2. The repo contains `.codex/skills/acceptance-criteria-test/SKILL.md` and `.codex/skills/rejection-report/SKILL.md`.
3. Each new skill clearly states when to use it, what artifact section it should produce, and what conditions should trigger escalation.
4. The new skills are consistent with the ticket, handoff, and QA report contracts described in `CODEX-TEAM.md`.
5. No Paperclip-specific orchestration assumptions are introduced into the new skill bodies.

## Definition Of Done
- All acceptance criteria are satisfied
- The ticket status is ready for QA after Engineer handoff exists
- QA can review the skill files using the handoff package without reconstructing the intended contracts from scratch

## Status
closed

## Notes
- This is the first pilot ticket for the Codex-native team runtime.
- The smallest reasonable assumption is that the pilot should validate the artifact flow before any scheduler or adapter work.
- Engineer handoff created at `ops/handoffs/T-001-codex-team-pilot.md`.
- QA sign-off recorded at `ops/qa/T-001-codex-team-pilot.md`.
