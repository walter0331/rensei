---
name: acceptance-criteria-test
description: Verify a Codex team ticket strictly against its acceptance criteria and record pass or fail with evidence. Use when QA receives a ticket and Engineer handoff for review.
---

# Acceptance Criteria Test

Use this skill when QA begins work on a ticket.

## Output

Write the `## Acceptance Criteria Results` section in `ops/qa/<ticket-id>.md`.

Follow the QA report contract in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

1. Read the original ticket.
2. Read the engineer handoff.
3. Copy each acceptance criterion into the QA report.
4. For each criterion:
   - define the assertion
   - perform the check
   - record `pass` or `fail`
   - attach short evidence
5. If a criterion is ambiguous, note the strictest reasonable interpretation used.
6. If a criterion cannot be tested, fail the ticket and explain why.

## Evidence Rules

Evidence should be:
- short
- reproducible
- tied to the exact criterion

Examples:
- changed file contains required section
- required artifact exists at the expected path
- actual content matches the documented format
- expected state is missing

## Decision Rules

- Criteria are the source of truth.
- Helpful behavior outside the criteria does not create a pass.
- Partial completion is a fail.
- Missing evidence is not a pass.

## Stop Conditions

Escalate if:
- criteria conflict with each other
- the ticket and handoff describe different expected behavior
- verifying one criterion would require expanding scope
