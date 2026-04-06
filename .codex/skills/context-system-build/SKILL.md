---
name: context-system-build
description: Implement a context compression, routing, filtering, or caching workflow with explicit tradeoffs, clear failure behavior, and a QA-ready test surface. Use when Engineer is building a context-engineering system from a scoped ticket.
---

# Context System Build

Use this skill when Engineer is implementing a context-engineering workflow.

## Output

Produce the implementation, update the handoff in `ops/handoffs/`, and document the interface contract and test surface.

## Workflow

1. Read the ticket and contract first.
2. Identify what input is kept, compressed, dropped, or rejected.
3. Define the fidelity tradeoff for any lossy step.
4. Implement the smallest system that satisfies the contract.
5. Record failure behavior for malformed, empty, or oversized input.
6. Hand QA a direct test surface.

## Build Rules

- Keep routing and compression decisions auditable.
- Prefer explicit rejection over plausible-but-wrong output.
- Do not forward full context when the ticket calls for filtering.
- Document assumptions that affect downstream consumers.

## Stop Conditions

Escalate if:
- preserving required information conflicts with the ticket's budget or size limits
- the ticket does not say what can be safely dropped
- implementation requires changing the contract materially
