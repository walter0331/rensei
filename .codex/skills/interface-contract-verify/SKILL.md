---
name: interface-contract-verify
description: Verify that an implementation or artifact matches its documented inputs, outputs, and failure behavior. Use when QA receives an Engineer handoff with an explicit contract to test.
---

# Interface Contract Verify

Use this skill when QA is validating a documented contract.

## Output

Write the `## Contract Verification` section in `ops/qa/<ticket-id>.md`.

## Workflow

1. Read the documented contract in the Engineer handoff.
2. Verify required inputs and input constraints.
3. Verify expected outputs and required output fields or sections.
4. Verify failure behavior where it is testable.
5. Record any divergence between documented and actual behavior.

## Decision Rules

- A documented contract that is not testable should be rejected.
- Helpful undocumented behavior does not repair a broken contract.
- Missing required output fields or sections are contract failures.

## Stop Conditions

Escalate if:
- the contract is too vague to test honestly
- verifying failure behavior would require unsafe or out-of-scope execution
- the contract conflicts with the ticket acceptance criteria
