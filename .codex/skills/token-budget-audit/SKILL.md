---
name: token-budget-audit
description: Compare claimed token budget expectations against actual observed or measurable behavior, then record variance and risk. Use when QA needs to validate a budget claim in an Engineer handoff.
---

# Token Budget Audit

Use this skill when Engineer has made a token budget claim worth testing.

## Output

Record the result in the QA report and compare actual or measured behavior to the handoff's `## Token Budget Note`.

## Workflow

1. Read the claimed budget or estimate.
2. Identify the happy path and worst-case path worth checking.
3. Measure or estimate actual cost using available tooling or evidence.
4. Compare actual or measured behavior to the claim.
5. Record variance and whether it affects sign-off.

## Decision Rules

- If precise measurement is unavailable, state the evidence source honestly.
- A budget claim with no basis should be flagged.
- Over-budget worst-case paths matter even when the happy path looks fine.

## Stop Conditions

Escalate if:
- no measurement or estimation basis exists
- the overrun is severe enough to invalidate the ticket
- verifying budget would require tooling or access not available in the current runtime
