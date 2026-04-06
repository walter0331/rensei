---
name: test-surface-handoff
description: Prepare an Engineer-to-QA handoff that tells QA exactly what to verify, with sample inputs, expected outputs, edge cases, and known limitations. Use when implementation is complete and the ticket is moving to QA.
---

# Test Surface Handoff

Use this skill when Engineer is done implementing and needs to prepare QA for verification.

## Output

Write the `## Test Surface` section in `ops/handoffs/<ticket-id>.md`.

Follow the handoff contract in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

1. Read the ticket acceptance criteria.
2. Map each criterion to at least one concrete verification step.
3. Provide sample inputs or reproduction steps.
4. State the expected output or expected artifact state.
5. List edge cases that deserve explicit testing.
6. List any known limitation that is intentionally out of scope.

## Required Coverage

QA should be able to answer these questions from the handoff alone:
- What should I test?
- How do I trigger it?
- What should happen?
- What are the risky edges?
- What is intentionally not part of this ticket?

## Good Handoff Rules

- Prefer direct instructions over broad advice.
- Name exact files when file output matters.
- If the ticket modifies a template or contract, point QA to the exact changed path.
- Keep the handoff focused on verification, not implementation history.
- Do not make QA rediscover acceptance criteria from scattered notes.

## Edge Case Guide

Always consider whether QA should test:
- missing required input
- malformed structure
- empty input
- repeat execution
- partial or stale prior artifacts

Include only the edge cases that are relevant to the ticket.

## Stop Conditions

Escalate if:
- the implementation is too unclear to describe a test surface honestly
- one or more acceptance criteria cannot be mapped to a verification step
- the ticket appears to require a new QA-only ticket
