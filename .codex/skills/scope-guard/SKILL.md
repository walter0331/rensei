---
name: scope-guard
description: Decide whether newly discovered work belongs inside the current ticket, should be rejected as out of scope, or should become a follow-up ticket. Use when scope starts to drift during PM, Engineer, or QA work.
---

# Scope Guard

Use this skill when new requirements or discoveries appear mid-ticket.

## Output

Update the current ticket notes in `ops/tickets/` or create a follow-up ticket using [ops/templates/ticket-template.md](../../../ops/templates/ticket-template.md).

## Workflow

1. Restate the newly discovered work.
2. Compare it to the current ticket goal, scope, and acceptance criteria.
3. Classify it as one of:
   - in-scope clarification
   - out-of-scope work
   - new follow-up ticket
4. Record the decision in the current ticket notes.
5. If needed, create a new ticket instead of expanding the current one silently.

## Decision Rules

- If QA could not sign off the original ticket without the new work, it may be in-scope.
- If the new work changes the goal or deliverable shape, it is usually a new ticket.
- If the new work affects multiple artifacts or roles, do not bury it inside one open ticket.

## Stop Conditions

Escalate if:
- scope classification changes the acceptance criteria materially
- more than one reasonable classification is possible
- the new work affects multiple open tickets
