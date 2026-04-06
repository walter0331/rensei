# T-002 Engineer Handoff

## Implementation Summary
- Added a reusable ticket template at `ops/templates/ticket-template.md`
- Structured the template to match the ticket artifact contract in `CODEX-TEAM.md`
- Used direct placeholders so PM can fill each section without reconstructing the format

## Interface Contract

### Inputs
- Required:
  - `CODEX-TEAM.md` ticket artifact contract
  - `ops/tickets/T-002-ticket-template-pack.md`
- Optional:
  - Prior pilot artifacts from `T-001`
- Constraints:
  - The template must stay markdown-first and easy to copy
  - The template must include the required ticket sections
  - The template must not introduce Paperclip-specific or heartbeat-specific assumptions

### Outputs
- Required artifact created:
  - `ops/templates/ticket-template.md`
- Required output properties:
  - Contains all required ticket sections from `CODEX-TEAM.md`
  - Uses fillable placeholder text in each section
  - Can be verified by file inspection alone

### Failure Behavior
- If the template were missing a required section, QA should reject the ticket.
- If the template introduced orchestration assumptions outside the ticket scope, QA should reject the ticket.
- If the runtime contract and the template structure conflicted, implementation should stop and return to PM.

## Files Changed
- `/ops/templates/ticket-template.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `ops/templates/ticket-template.md` exists.
- Acceptance criterion 2:
  - Verify the template includes:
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
- Acceptance criterion 3:
  - Verify each section uses placeholder text or comments that PM can fill directly.
- Acceptance criterion 4:
  - Search the template for `Paperclip`, `paperclip`, or `heartbeat`.
  - Confirm none of those assumptions appear.
- Acceptance criterion 5:
  - Verify the template can be reviewed by file inspection alone without consulting unstated structure.

Sample inputs / reproduction steps:
- Open `ops/templates/ticket-template.md`.
- Compare the headings against the ticket contract in `CODEX-TEAM.md`.
- Inspect each section for fillable placeholders.
- Run a text search for prohibited orchestration terms.

Expected outputs:
- One ticket template file exists at the required path.
- The file matches the expected ticket structure.
- The file is concise and directly usable by PM.

Edge cases:
- A required section exists only implicitly or is merged into another section.
- A section exists but does not provide fillable placeholder text.
- The template includes platform-specific execution assumptions.

Known limitations:
- This ticket creates the template only; it does not update existing tickets to use it.
- This ticket does not change the runtime contract in `CODEX-TEAM.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a single local markdown template.

## Assumptions Log
- Assumed PM benefits more from a single copyable template than from a multi-file pack at this stage.
- Assumed section-level placeholder text is sufficient without adding procedural instructions into the template body.
