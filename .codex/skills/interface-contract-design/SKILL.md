---
name: interface-contract-design
description: Define the input shape, output shape, and failure behavior for a Codex team implementation before or during engineer work. Use when a ticket changes a tool, workflow artifact, prompt, schema, or handoff format.
---

# Interface Contract Design

Use this skill when Engineer starts a ticket that produces or changes a structured artifact, tool, or workflow step.

## Output

Write the `## Interface Contract` section in `ops/handoffs/<ticket-id>.md`.

When useful, draft the contract before implementation starts and refine it after the implementation is real.

Follow the handoff contract in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

1. Read the ticket acceptance criteria first.
2. Identify what the artifact or tool receives.
3. Identify what it must return or produce.
4. Identify how failure is surfaced.
5. Identify any invariants QA can verify directly.
6. Keep the contract concrete enough that another agent can test it without guessing.

## Minimum Contract Shape

Document:
- Inputs
- Outputs
- Failure behavior

For each area, state:
- required fields or conditions
- optional fields or conditions
- constraints or limits

## Good Contract Rules

- Prefer observable behavior over internal design notes.
- Define failure loudly rather than implying graceful behavior.
- If output is a file or document, specify required sections.
- If output is status-based, specify allowed states.
- If the ticket changes an existing contract, note what changed.

## Example Contract Questions

- What exact artifact is created or updated?
- What fields or sections are required?
- What counts as malformed input?
- What should happen if required context is missing?
- What should QA be able to verify from the final artifact alone?

## Stop Conditions

Escalate if:
- the ticket cannot be implemented without inventing a contract the PM did not imply
- multiple incompatible contract shapes would satisfy the request
- failure behavior has product impact beyond the ticket scope
