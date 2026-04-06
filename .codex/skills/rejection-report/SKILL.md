---
name: rejection-report
description: Write a clear QA rejection report with failures, severity, reproduction, and expected fixes for a Codex team ticket. Use when any acceptance criterion, contract element, or critical edge case fails.
---

# Rejection Report

Use this skill when QA cannot sign off a ticket.

## Output

Write the `## Outcome`, `## Findings`, and `## Decision` sections in `ops/qa/<ticket-id>.md`.

Follow the QA report contract in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

1. Mark outcome as `rejection`.
2. Record what failed in concrete terms.
3. For each finding, capture:
   - severity
   - reproduction
   - expected behavior
   - actual behavior
4. State what must change for the ticket to pass.
5. State what does not need to change when that prevents unnecessary rework.
6. Return the report to PM through the normal artifact flow.

## Severity Guide

- `blocker` - ticket cannot be accepted at all
- `major` - core requirement failed but the system is still inspectable
- `minor` - not acceptable for sign-off, but limited in blast radius

Use the lowest severity that still accurately describes the impact.

## Good Rejection Rules

- Be precise, not theatrical.
- Report the failure, not the engineer's intent.
- Prefer one reproducible finding over vague commentary.
- Separate required fixes from optional future improvements.
- If multiple findings exist, order them by impact on sign-off.

## Stop Conditions

Escalate if:
- the same rejection reason has already been issued twice
- the failure implies ticket scope is wrong
- the finding affects more than the current ticket
