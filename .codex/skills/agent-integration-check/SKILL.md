---
name: agent-integration-check
description: Verify that a tool or artifact can be safely consumed by another agent or runtime step, including contract shape, handoff format, and failure handling. Use when Engineer is integrating outputs into the broader agent workflow.
---

# Agent Integration Check

Use this skill when a build affects a downstream agent or workflow step.

## Output

Record the integration assumptions in the handoff and, if needed, in the ticket notes.

## Workflow

1. Identify the consuming agent or workflow.
2. Compare the produced contract to the downstream expectation.
3. Check handoff format, required fields, and failure behavior.
4. Note any runtime assumptions:
   - stateless vs stateful use
   - artifact path expectations
   - retry behavior
5. Flag any mismatch before handoff.

## Decision Rules

- Do not assume downstream agents will infer missing fields.
- Prefer explicit incompatibility notes over silent adaptation.
- If integration depends on tooling not yet present, state that clearly.

## Stop Conditions

Escalate if:
- the downstream contract is undocumented
- the integration requires changing multiple open tickets
- the output is only conditionally compatible and the condition is uncontrolled
