---
name: prompt-tool-verify
description: Verify a prompt-driven tool against its schema, edge cases, and known failure modes such as truncation, refusal, and hallucination. Use when QA is testing a generation workflow rather than a static artifact.
---

# Prompt Tool Verify

Use this skill when QA is validating prompt-driven behavior.

## Output

Record the results in the QA report, especially `## Acceptance Criteria Results`, `## Edge Cases Tested`, and `## Findings`.

## Workflow

1. Test the happy path.
2. Test minimum and maximum valid inputs.
3. Test adversarial or contradictory input.
4. Check schema or structure compliance.
5. Check for:
   - truncation
   - refusal handling
   - hallucinated content
6. Record pass/fail with evidence.

## Decision Rules

- Schema compliance matters more than stylistic quality.
- A generation tool that only works on clean input is not verified.
- If output content cannot be traced back to input where required, flag hallucination risk.

## Stop Conditions

Escalate if:
- the expected output schema is undefined
- the runtime cannot safely exercise a claimed failure mode
- the tool's behavior changes substantially across repeated runs without explanation
