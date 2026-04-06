---
name: context-tool-spec
description: Turn a fuzzy idea for a context-engineering tool into a clear PM ticket with defined inputs, outputs, rejection rules, and QA-verifiable acceptance criteria. Use when PM is specifying a new context compression, routing, or filtering tool.
---

# Context Tool Spec

Use this skill when PM is defining a new context-engineering tool.

## Output

Create or update a ticket in `ops/tickets/`.

## Workflow

1. Define what the tool receives.
2. Define what the tool produces.
3. Define what the tool must preserve, compress, drop, route, or reject.
4. Define failure behavior for missing, malformed, or oversized input.
5. Write acceptance criteria that QA can verify without guessing implementation intent.

## Spec Questions

- What exact input artifact or structure does the tool receive?
- What exact output artifact or structure should downstream agents get?
- What information must never be dropped?
- What information must never be forwarded?
- What should happen on bad input or size limits?

## Decision Rules

- Prefer observable contracts over implementation prescriptions.
- If the output feeds another agent, specify the downstream expectation explicitly.
- Include non-goals so Engineer does not broaden scope.

## Stop Conditions

Escalate if:
- the request does not imply a stable input/output contract
- multiple incompatible output contracts seem equally valid
- the tool would require project-wide context to define correctly
