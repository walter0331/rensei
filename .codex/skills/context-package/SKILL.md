---
name: context-package
description: Build a scoped context package for a Codex team ticket by selecting only the files, prior outputs, and constraints needed by the assignee. Use before handing a ticket to the engineer or QA.
---

# Context Package

Use this skill when PM is preparing a ticket for handoff.

The goal is not completeness.
The goal is sufficiency with minimal noise.

## Output

Update the `## Context Package` section of a ticket in `ops/tickets/`.

Follow the ticket contract in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

1. Read the ticket goal, scope, and acceptance criteria first.
2. Identify which files the assignee will actually touch or inspect.
3. Include prior artifacts only if they affect the current ticket:
   - previous ticket
   - engineer handoff
   - QA report
4. Exclude unrelated project history, references, and broad repo tours.
5. Add constraints that materially affect execution:
   - safety limits
   - file ownership concerns
   - format requirements
   - budget limits
6. Keep the package short enough that another agent can act on it immediately.

## Context Selection Rules

Include:
- the exact target files
- one or two adjacent files when they affect behavior
- prior artifacts that define expected behavior
- explicit constraints from the user or contract

Exclude:
- whole-directory listings unless the directory itself is the subject
- files that are only vaguely related
- historical notes that do not change the task
- references not needed for the current acceptance criteria

## QA-Specific Packaging

When preparing context for QA, include:
- the original ticket
- the engineer handoff
- the changed files
- any known edge cases

Do not assume QA should rediscover the test surface from scratch.

## Stop Conditions

Escalate if:
- the assignee cannot act without missing source material
- the context package would require project-wide knowledge to be correct
- the acceptance criteria and available files disagree
