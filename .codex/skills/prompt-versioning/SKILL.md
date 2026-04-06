---
name: prompt-versioning
description: Track meaningful prompt changes with a version note, change summary, downstream impact note, and regression awareness. Use when a prompt-driven tool is modified after its first accepted version.
---

# Prompt Versioning

Use this skill when updating an existing prompt-driven artifact.

## Output

Record versioning and change notes in the ticket, handoff, or adjacent prompt artifact documentation.

## Workflow

1. Identify what changed in the prompt artifact.
2. State why it changed.
3. Note any expected effect on outputs or downstream consumers.
4. Reference prior accepted behavior that should still hold.
5. Hand QA enough context to run regression checks.

## Decision Rules

- Version meaningful behavioral changes, not every wording tweak.
- Always state downstream impact when the prompt feeds another tool or agent.
- If no regression expectation is stated, QA cannot protect prior behavior well.

## Stop Conditions

Escalate if:
- the prior accepted behavior is unknown
- the change affects multiple downstream consumers and impact is unclear
- the prompt cannot be versioned without creating a broader artifact policy
