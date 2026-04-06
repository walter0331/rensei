---
name: work-cycle-triage
description: Review the current ticket queue for one PM coordination cycle, identify blocked or ready work, and decide what should be routed, retried, escalated, or closed. Use when PM is running a manual or coordinated work cycle in the Codex runtime.
---

# Work Cycle Triage

Use this skill when PM is reviewing the current state of work.

## Output

Update a PM cycle record using [ops/templates/pm-work-cycle-template.md](../../../ops/templates/pm-work-cycle-template.md) or an equivalent PM artifact.

## Workflow

1. Review open tickets in `ops/tickets/`.
2. Check whether each ticket is:
   - open
   - ready for QA
   - blocked
   - closed
3. Match ready-for-QA tickets with their handoffs in `ops/handoffs/`.
4. Match closed or rejected work with QA reports in `ops/qa/`.
5. Decide what PM should do next:
   - route to Engineer
   - route to QA
   - close
   - defer
   - escalate

## Decision Rules

- Prefer concrete artifact paths over narrative status.
- A ticket without the required downstream artifact is not ready for the next step.
- Repeated blockers should be escalated, not restated.
- Closure requires a QA report when the ticket calls for QA.

## Stop Conditions

Escalate if:
- ticket status and artifact state disagree
- a blocker affects more than one open ticket
- the next action depends on a missing human decision
