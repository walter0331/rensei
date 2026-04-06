---
name: qa-gate
description: Run the PM-side QA routing and closure gate for a Codex team ticket. Use when engineer work is complete and the ticket must either be sent to QA, returned for rework, or closed after sign-off.
---

# QA Gate

Use this skill when an engineer says a ticket is complete or when a QA report arrives.

## Output

Update ticket status in `ops/tickets/` and ensure the matching handoff/report files exist in:
- `ops/handoffs/`
- `ops/qa/`

Follow the artifact contracts in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

### When Engineer Says "Complete"

1. Confirm the ticket exists and has acceptance criteria.
2. Confirm an engineer handoff exists or is being produced.
3. Check that the handoff includes:
   - implementation summary
   - interface contract
   - files changed
   - test surface
4. If the handoff is incomplete, return the work for completion before QA.
5. If the handoff is complete, set ticket status to `ready-for-qa`.
6. Route the ticket, original criteria, and handoff to QA.

### When QA Returns A Report

1. Read the reported outcome.
2. If outcome is `sign-off`:
   - verify all criteria are recorded
   - set ticket status to `closed`
3. If outcome is `rejection`:
   - set ticket status to `open` or `blocked`, whichever is more accurate
   - log the QA finding in the ticket notes
   - create or queue follow-up engineer work
4. Do not close a ticket without a QA report.

## Decision Rules

- Missing QA report means no closure.
- Partial pass is still rejection.
- New scope discovered during QA becomes a new ticket, not a silent expansion.
- PM routes findings. QA does not negotiate scope directly with Engineer.

## Escalate When

- engineer and QA disagree about the same criterion twice
- QA reports contradictory or untestable criteria
- a fix would affect multiple open tickets
