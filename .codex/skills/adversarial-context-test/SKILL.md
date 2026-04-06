---
name: adversarial-context-test
description: Stress-test a context compression, routing, or filtering workflow with malformed, oversized, empty, and boundary-case inputs. Use when QA needs to verify that a context system fails safely rather than producing plausible-but-wrong output.
---

# Adversarial Context Test

Use this skill when QA is testing a context-engineering workflow.

## Output

Record edge-case results in the `## Edge Cases Tested` and `## Findings` sections of `ops/qa/<ticket-id>.md`.

## Workflow

1. Identify the risky edges for the current system.
2. Test:
   - empty input
   - malformed input
   - oversized input
   - boundary-size input
3. Check whether critical information is preserved or rejected correctly.
4. Look for silent degradation or plausible-but-wrong output.
5. Record evidence and severity.

## Decision Rules

- Silent wrong output is more severe than loud rejection.
- If compression fidelity cannot be inspected directly, say what evidence was available.
- Do not invent new acceptance criteria, but do test the documented risky edges.

## Stop Conditions

Escalate if:
- the system fails in a way that affects other open tickets
- safe adversarial testing is impossible with the available artifacts
- the ticket never defined what information must survive compression
