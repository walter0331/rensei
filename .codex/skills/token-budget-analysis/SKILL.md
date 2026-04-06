---
name: token-budget-analysis
description: Analyze likely token cost across happy-path and worst-case execution paths, then record the risk and mitigation plan. Use before shipping a context-engineering or prompt-driven workflow where size and cost constraints matter.
---

# Token Budget Analysis

Use this skill when a ticket has meaningful context-window or cost risk.

## Output

Write the `## Token Budget Note` section in `ops/handoffs/<ticket-id>.md`.

## Workflow

1. Identify the main execution paths.
2. Estimate the likely token cost of each path.
3. Identify the worst-case path.
4. Compare the estimate to the allowed budget, if one exists.
5. If risk is high, propose compression, truncation, or rejection behavior.

## Decision Rules

- Separate happy-path estimates from worst-case estimates.
- If the estimate is weak, say so rather than presenting false precision.
- If MCP or tooling can provide measurement, use it as evidence, but keep the workflow judgment here.

## Stop Conditions

Escalate if:
- the ticket requires a budget with no measurable basis
- the worst-case path clearly exceeds acceptable limits
- no safe mitigation exists within the ticket scope
