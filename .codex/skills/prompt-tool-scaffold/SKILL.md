---
name: prompt-tool-scaffold
description: Build a prompt-driven generation workflow with a defined output contract, explicit failure modes, and a QA-ready verification surface. Use when Engineer is implementing a prompt-based tool rather than a plain template or static artifact.
---

# Prompt Tool Scaffold

Use this skill when the deliverable depends on prompt-driven generation.

## Output

Produce the prompt artifact or implementation and document the contract and QA handoff in `ops/handoffs/`.

## Workflow

1. Define the output contract before writing the prompt.
2. State how the tool should respond to malformed or incomplete input.
3. Design for schema compliance, not best-effort prose.
4. Call out failure modes:
   - hallucination
   - schema drift
   - truncation
   - refusal
5. Give QA explicit test cases for the prompt behavior.

## Build Rules

- Treat the prompt as a maintained artifact, not a throwaway string.
- Prefer structured outputs over freeform output when downstream tooling depends on shape.
- Name the expected failure behavior explicitly.

## Stop Conditions

Escalate if:
- the output contract cannot be described concretely
- the ticket requires a model behavior guarantee the runtime cannot provide
- downstream consumers are unspecified
