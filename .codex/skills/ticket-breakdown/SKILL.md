---
name: ticket-breakdown
description: Break a fuzzy goal into one or more small, verifiable tickets for the Codex PM -> Engineer -> QA team. Use when a request is too broad to hand directly to implementation and needs scope, acceptance criteria, and assignment.
---

# Ticket Breakdown

Use this skill when PM receives a goal, feature request, or ambiguous task and needs to turn it into assignable work.

## Output

Write one ticket file per unit of work in `ops/tickets/`.

Follow the ticket contract in [CODEX-TEAM.md](../../../CODEX-TEAM.md).

## Workflow

1. Restate the goal in one sentence.
2. Identify the smallest user-visible or system-verifiable outcomes.
3. Split work so each ticket has one clear assignee and one clear proof of completion.
4. Keep implementation and verification separate:
   - Engineer tickets change the system.
   - QA tickets verify a completed engineer ticket when needed.
5. Write explicit scope boundaries:
   - what is in
   - what is out
6. Write acceptance criteria that can be tested without guessing intent.
7. Add only the context the assignee needs.
8. If a missing constraint blocks correct scoping, state the smallest reasonable assumption in `Notes`.

## Sizing Rules

- Prefer one ticket that can be verified in one pass.
- Split when a ticket would require more than one distinct deliverable.
- Split when one part can be tested independently from another.
- Do not create a ticket that says "implement everything."

## Good Acceptance Criteria

Acceptance criteria should be:
- observable
- specific
- testable
- silent on implementation unless the implementation detail is itself a requirement

Prefer:
- "Creates `ops/tickets/<id>.md` with all required sections"
- "Writes a QA report with pass/fail recorded per criterion"

Avoid:
- "Handles tickets properly"
- "Improves workflow"

## Assignee Rules

- Assign to `platform-engineer` when the task changes files, code, prompts, schemas, or runtime behavior.
- Assign to `qa` when the task is verification-only and depends on an existing implementation or handoff.

## Stop Conditions

Stop and escalate instead of inventing structure when:
- the goal mixes unrelated outcomes that need product prioritization
- the user intent is too unclear to define acceptance criteria
- the task depends on missing external authority or approval
