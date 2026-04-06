# T-003 Engineer Handoff

## Implementation Summary
- Added a reusable engineer handoff template at `ops/templates/engineer-handoff-template.md`
- Structured it to match the Engineer handoff artifact contract in `CODEX-TEAM.md`
- Included prompts for sample inputs, expected outputs, edge cases, and known limitations inside the test surface section

## Interface Contract

### Inputs
- Required:
  - `CODEX-TEAM.md` handoff artifact contract
  - `ops/tickets/T-003-engineer-handoff-template.md`
- Optional:
  - `ops/handoffs/T-001-codex-team-pilot.md`
  - `.codex/skills/interface-contract-design/SKILL.md`
  - `.codex/skills/test-surface-handoff/SKILL.md`
- Constraints:
  - The template must stay compact enough for routine Engineer use
  - The template must include the required handoff sections
  - The template must remain inspection-verifiable by QA
  - The template must not introduce Paperclip-specific or heartbeat-specific assumptions

### Outputs
- Required artifact created:
  - `ops/templates/engineer-handoff-template.md`
- Required output properties:
  - Contains implementation summary, interface contract, files changed, test surface, token budget note, and assumptions log
  - Prompts for sample inputs, expected outputs, edge cases, and known limitations
  - Can be verified by file inspection alone

### Failure Behavior
- If a required handoff section were missing, QA should reject the ticket.
- If the template failed to prompt for test-surface evidence, QA should reject the ticket.
- If the template introduced orchestration behavior outside the ticket scope, QA should reject the ticket.

## Files Changed
- `/ops/templates/engineer-handoff-template.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `ops/templates/engineer-handoff-template.md` exists.
- Acceptance criterion 2:
  - Verify the template includes:
    - implementation summary
    - interface contract
    - files changed
    - test surface
    - token budget note
    - assumptions log
- Acceptance criterion 3:
  - Verify the test surface section prompts for:
    - sample inputs or reproduction steps
    - expected outputs
    - edge cases
    - known limitations
- Acceptance criterion 4:
  - Search the template for `Paperclip`, `paperclip`, or `heartbeat`.
  - Confirm none of those assumptions appear.
- Acceptance criterion 5:
  - Verify the template is reviewable by file inspection alone without reconstructing required structure from `CODEX-TEAM.md`.

Sample inputs / reproduction steps:
- Open `ops/templates/engineer-handoff-template.md`.
- Compare the headings and subheadings against the handoff contract in `CODEX-TEAM.md`.
- Inspect the test surface section for the required prompt areas.
- Run a text search for prohibited orchestration terms.

Expected outputs:
- One Engineer handoff template file exists at the required path.
- The file matches the expected handoff structure.
- The file gives Engineer enough prompts to prepare QA-ready handoffs consistently.

Edge cases:
- A required top-level section is present but missing critical substructure.
- The test surface omits one of the required prompt areas.
- The template adds workflow automation or cross-agent behavior outside the ticket scope.

Known limitations:
- This ticket creates the reusable template only; it does not backfill older handoffs.
- This ticket does not change the runtime contract in `CODEX-TEAM.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a single local markdown template.

## Assumptions Log
- Assumed a compact single-file template is more useful than a more detailed SOP at this stage.
- Assumed the template should emphasize QA verification needs rather than Engineer implementation history.
