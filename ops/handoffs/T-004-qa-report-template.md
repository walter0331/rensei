# T-004 Engineer Handoff

## Implementation Summary
- Added a reusable QA report template at `ops/templates/qa-report-template.md`
- Structured it to support both sign-off and rejection in the same artifact shape
- Included space for criterion-level evidence so QA can record pass/fail without changing the template structure

## Interface Contract

### Inputs
- Required:
  - `CODEX-TEAM.md` QA report artifact contract
  - `ops/tickets/T-004-qa-report-template.md`
- Optional:
  - `ops/qa/T-001-codex-team-pilot.md`
  - `.codex/skills/acceptance-criteria-test/SKILL.md`
  - `.codex/skills/rejection-report/SKILL.md`
- Constraints:
  - The template must stay short enough for routine QA use
  - The template must include all required QA sections
  - The template must support both sign-off and rejection without structural edits
  - The template must not introduce Paperclip-specific or heartbeat-specific assumptions

### Outputs
- Required artifact created:
  - `ops/templates/qa-report-template.md`
- Required output properties:
  - Contains outcome, acceptance criteria results, contract verification, edge cases tested, findings, and decision
  - Includes evidence space under each acceptance criterion
  - Can be verified by file inspection alone

### Failure Behavior
- If a required QA report section were missing, QA should reject the ticket.
- If the template could not express both sign-off and rejection without restructuring, QA should reject the ticket.
- If the template introduced orchestration assumptions outside the ticket scope, QA should reject the ticket.

## Files Changed
- `/ops/templates/qa-report-template.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `ops/templates/qa-report-template.md` exists.
- Acceptance criterion 2:
  - Verify the template includes:
    - outcome
    - acceptance criteria results
    - contract verification
    - edge cases tested
    - findings
    - decision
- Acceptance criterion 3:
  - Verify the template supports both `sign-off` and `rejection` in the same structure.
  - Verify there is space for evidence under each acceptance criterion.
- Acceptance criterion 4:
  - Search the template for `Paperclip`, `paperclip`, or `heartbeat`.
  - Confirm none of those assumptions appear.
- Acceptance criterion 5:
  - Verify the template is reviewable by file inspection alone without inferring required sections from prior reports.

Sample inputs / reproduction steps:
- Open `ops/templates/qa-report-template.md`.
- Compare the headings against the QA report contract in `CODEX-TEAM.md`.
- Inspect the acceptance criteria results section for criterion-level evidence placeholders.
- Inspect the findings and decision sections to ensure both sign-off and rejection fit the same structure.
- Run a text search for prohibited orchestration terms.

Expected outputs:
- One QA report template file exists at the required path.
- The file matches the expected QA report structure.
- The file is usable for both pass and fail outcomes without structural changes.

Edge cases:
- A required section is present but too vague to capture evidence.
- The template favors sign-off only and does not support rejection clearly.
- The template introduces workflow behavior outside the ticket scope.

Known limitations:
- This ticket creates the reusable template only; it does not migrate older QA reports.
- This ticket does not change the runtime contract in `CODEX-TEAM.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a single local markdown template.

## Assumptions Log
- Assumed a single shared QA report structure is better than separate pass/fail templates at this stage.
- Assumed explicit evidence placeholders are sufficient without embedding a full QA SOP into the template.
