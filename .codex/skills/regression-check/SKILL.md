---
name: regression-check
description: Verify that previously accepted behavior still holds after a change by replaying prior accepted cases or artifact expectations. Use when QA is reviewing a modification to an existing tool, template, or workflow.
---

# Regression Check

Use this skill when the ticket modifies something that already had an accepted version.

## Output

Record regression results in the QA report.

## Workflow

1. Identify the prior accepted artifact, ticket, or report.
2. List what behavior should not have changed.
3. Re-run or re-check the accepted cases where possible.
4. Compare current behavior or artifact shape to the prior accepted state.
5. Flag any regression before assessing new improvements as a pass.

## Decision Rules

- A regression in previously accepted behavior is a blocker unless explicitly allowed.
- If prior accepted behavior is not documented, say so and narrow the regression claim.
- Do not let new features hide broken old expectations.

## Stop Conditions

Escalate if:
- there is no trustworthy prior accepted baseline
- the change intentionally breaks old behavior but no migration note exists
- the regression blast radius reaches beyond the current ticket
