# T-001 Engineer Handoff

## Implementation Summary
- Added the remaining core Codex team skills under `.codex/skills/`:
  - `interface-contract-design`
  - `test-surface-handoff`
  - `acceptance-criteria-test`
  - `rejection-report`
- Kept each skill aligned to the file-based runtime contract in `CODEX-TEAM.md`
- Avoided adding scheduling, automation, or Paperclip-specific runtime assumptions

## Interface Contract

### Inputs
- Required:
  - Existing runtime contract in `CODEX-TEAM.md`
  - Existing PM-side skills in `.codex/skills/`
  - Ticket acceptance criteria in `ops/tickets/T-001-codex-team-pilot.md`
- Optional:
  - `agents/platform-engineer/skills-to-create.md`
  - `agents/qa/skills-to-create.md`
- Constraints:
  - New skill files must stay concise
  - New skill files must describe when to use the skill
  - New skill files must specify the artifact section they are meant to produce
  - New skill files must include escalation conditions

### Outputs
- Required artifacts created:
  - `.codex/skills/interface-contract-design/SKILL.md`
  - `.codex/skills/test-surface-handoff/SKILL.md`
  - `.codex/skills/acceptance-criteria-test/SKILL.md`
  - `.codex/skills/rejection-report/SKILL.md`
- Required output properties:
  - Each file has valid skill frontmatter with `name` and `description`
  - Each file maps to the ticket, handoff, or QA report artifacts defined in `CODEX-TEAM.md`
  - Each file describes trigger/use conditions and escalation boundaries

### Failure Behavior
- If the runtime contract in `CODEX-TEAM.md` were missing or contradictory, implementation should stop and return to PM for clarification.
- If a skill required platform-specific orchestration assumptions to be coherent, that assumption should be logged and escalated instead of embedded.
- If acceptance criteria could not be mapped to the new skills directly, the ticket should return to PM rather than silently broadening scope.

## Files Changed
- `/.codex/skills/interface-contract-design/SKILL.md`
- `/.codex/skills/test-surface-handoff/SKILL.md`
- `/.codex/skills/acceptance-criteria-test/SKILL.md`
- `/.codex/skills/rejection-report/SKILL.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `.codex/skills/interface-contract-design/SKILL.md` exists.
  - Verify `.codex/skills/test-surface-handoff/SKILL.md` exists.
- Acceptance criterion 2:
  - Verify `.codex/skills/acceptance-criteria-test/SKILL.md` exists.
  - Verify `.codex/skills/rejection-report/SKILL.md` exists.
- Acceptance criterion 3:
  - In each of the four new skill files, verify there is a clear use/trigger statement.
  - Verify each file states what artifact section it should produce.
  - Verify each file includes explicit escalation or stop conditions.
- Acceptance criterion 4:
  - Compare each skill body against the ticket, handoff, and QA report sections in `CODEX-TEAM.md`.
  - Verify the two Engineer skills reference handoff output.
  - Verify the two QA skills reference QA report output.
- Acceptance criterion 5:
  - Search the four new skill files for `Paperclip`, `paperclip`, or `heartbeat`.
  - Confirm none of those platform-specific orchestration assumptions appear in the skill bodies.

Sample inputs / reproduction steps:
- Open `CODEX-TEAM.md` and use it as the source of truth for the artifact contract.
- Open each new skill file and compare its declared output section against the runtime contract.
- Run a text search across the four new skill files for prohibited orchestration terms.

Expected outputs:
- All four skill files are present.
- The skills are concise and readable.
- The skills point to the correct artifact contract sections.
- No platform-specific orchestration assumptions are introduced in the new skill bodies.

Edge cases:
- A skill exists but omits escalation conditions.
- A skill references the wrong artifact type or wrong section.
- A skill introduces external orchestration language not present in the ticket scope.
- A skill is too vague for QA to determine what it is supposed to produce.

Known limitations:
- This ticket does not validate the full runtime by execution, only by artifact review.
- This ticket does not include automation, scheduling, or external adapter behavior.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a small set of local markdown skill files and a handoff artifact.

## Assumptions Log
- Assumed the pilot should validate the file contract and role loop before any orchestration concerns.
- Assumed repo-relative file paths in the handoff are sufficient for QA review inside the shared workspace.
