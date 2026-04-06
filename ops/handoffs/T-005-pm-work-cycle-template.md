# T-005 Engineer Handoff

## Implementation Summary
- Added a reusable PM work-cycle template at `ops/templates/pm-work-cycle-template.md`
- Structured it to support routine PM coordination in the current file-based Codex runtime
- Kept it lightweight and path-based so PM can reference concrete artifacts rather than broad status summaries

## Interface Contract

### Inputs
- Required:
  - `CODEX-TEAM.md`
  - `ops/tickets/T-005-pm-work-cycle-template.md`
- Optional:
  - Existing ticket, handoff, and QA templates under `ops/templates/`
  - Closed pilot tickets under `ops/tickets/`
- Constraints:
  - The template must remain useful in manual or coordinated mode
  - The template must not assume scheduling, persistence, or external orchestration
  - The template must reference concrete artifact paths rather than vague progress language

### Outputs
- Required artifact created:
  - `ops/templates/pm-work-cycle-template.md`
- Required output properties:
  - Contains cycle goal, open tickets, ready for QA, blocked tickets, closure decisions, next actions, and notes
  - Uses fillable placeholders that point PM toward concrete artifact paths
  - Can be verified by file inspection alone

### Failure Behavior
- If a required section were missing, QA should reject the ticket.
- If the template relied on persistent agents, heartbeat cycles, or external orchestration, QA should reject the ticket.
- If the template encouraged vague status notes instead of artifact references, QA should reject the ticket.

## Files Changed
- `/ops/templates/pm-work-cycle-template.md`

## Test Surface
- Acceptance criterion 1:
  - Verify `ops/templates/pm-work-cycle-template.md` exists.
- Acceptance criterion 2:
  - Verify the template includes:
    - cycle goal
    - open tickets
    - ready for QA
    - blocked tickets
    - closure decisions
    - next actions
- Acceptance criterion 3:
  - Verify the template prompts PM to reference artifact paths in `ops/tickets/`, `ops/handoffs/`, and `ops/qa/`.
- Acceptance criterion 4:
  - Search the template for `Paperclip`, `paperclip`, `heartbeat`, or persistent-agent assumptions.
  - Confirm none of those assumptions appear.
- Acceptance criterion 5:
  - Verify the template is reviewable by file inspection alone without needing other artifacts to infer structure.

Sample inputs / reproduction steps:
- Open `ops/templates/pm-work-cycle-template.md`.
- Compare the headings against the ticket acceptance criteria.
- Inspect each list item pattern for concrete artifact-path prompts.
- Run a text search for prohibited orchestration terms.

Expected outputs:
- One PM work-cycle template file exists at the required path.
- The file gives PM a repeatable structure for one coordination cycle.
- The file remains lightweight and aligned with the current runtime.

Edge cases:
- A section exists but uses vague wording with no artifact-path reference.
- The template implies autonomous scheduling or persistent background agents.
- The template adds more process overhead than the current runtime needs.

Known limitations:
- This ticket creates the PM cycle template only; it does not automate cycle execution.
- This ticket does not change the runtime contract in `CODEX-TEAM.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a single local markdown template.

## Assumptions Log
- Assumed PM needs a lightweight checklist-like template rather than a full project management document.
- Assumed artifact-path references are more useful than narrative status updates in this repo.
