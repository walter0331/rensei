# Codex Team Runtime

## Purpose

This document defines the minimum runtime needed to operate the `PM -> Engineer -> QA` team inside Codex.

It is intentionally lightweight.
The goal is not to recreate a full orchestration platform inside this repo.
The goal is to make one reliable team loop work in a shared workspace.

## What Codex Can Do Now

Codex is already sufficient for:
- reading and editing the shared repository
- delegating bounded subtasks
- preserving role boundaries through agent prompts and local files
- producing structured artifacts for handoff and review

Codex is not, by itself, a full company control plane.
It does not natively provide:
- org chart state
- ticket database
- automated cycle scheduling
- company-level budget governance
- persistent autonomous operations across sessions

Because of that, the Codex runtime should be file-based first.

## Operating Model

The default loop is:

1. PM creates a ticket.
2. Engineer implements against the ticket.
3. Engineer writes a handoff package for QA.
4. QA verifies against acceptance criteria.
5. PM closes the ticket or opens follow-up work.

All state is represented by files in the repository.

## Directory Layout

Create and use these directories:

- `ops/tickets/` - ticket specs owned by PM
- `ops/handoffs/` - implementation handoffs from Engineer to QA
- `ops/qa/` - QA sign-off and rejection reports
- `.codex/skills/` - Codex-native team skills

## Artifact Contract

### Ticket

Path pattern:

- `ops/tickets/<ticket-id>.md`

Required sections:

```md
# <ticket-id> <title>

## Owner
PM

## Assignee
platform-engineer | qa

## Goal
One-sentence outcome.

## Scope
- What is included
- What is explicitly excluded

## Context Package
- Relevant files
- Prior outputs
- Constraints

## Acceptance Criteria
1. ...
2. ...

## Definition Of Done
- ...

## Status
open | in-progress | blocked | ready-for-qa | closed

## Notes
- Assumptions
- Escalations
```

### Engineer Handoff

Path pattern:

- `ops/handoffs/<ticket-id>.md`

Required sections:

```md
# <ticket-id> Engineer Handoff

## Implementation Summary
- What changed

## Interface Contract
- Inputs
- Outputs
- Failure behavior

## Files Changed
- /absolute-or-repo-relative-path

## Test Surface
- What QA should verify
- Sample inputs
- Expected outputs
- Edge cases

## Token Budget Note
- Only when relevant

## Assumptions Log
- Any low-risk assumptions made
```

### QA Report

Path pattern:

- `ops/qa/<ticket-id>.md`

Required sections:

```md
# <ticket-id> QA Report

## Outcome
sign-off | rejection

## Acceptance Criteria Results
1. pass | fail - evidence
2. pass | fail - evidence

## Contract Verification
- pass | fail per contract area

## Edge Cases Tested
- input -> result

## Findings
- severity
- reproduction
- expected vs actual

## Decision
- Ticket approved
- Ticket returned to PM
```

## Role Mapping In Codex

### PM

PM may be:
- the main Codex agent acting as coordinator, or
- a dedicated PM prompt/package used to create and route tickets

PM is responsible for:
- ticket decomposition
- context scoping
- routing work
- closure discipline

PM should not:
- implement code
- self-approve QA

### Engineer

Engineer is responsible for:
- implementation
- interface contract clarity
- assumptions logging
- QA handoff quality

Engineer should not:
- redefine ticket scope
- self-sign off

### QA

QA is responsible for:
- criteria-based verification
- adversarial testing
- clear sign-off or rejection

QA should not:
- patch implementation
- bypass PM routing

## Execution Modes

This team can run in three modes.

### 1. Manual Mode

One human/user drives the sequence.
Codex switches roles based on the relevant package and writes the files.

This is the best starting point.

### 2. Coordinated Mode

One main Codex agent acts as PM and delegates bounded tasks to sub-agents for Engineer or QA work.

This is the best mode after the first successful pilot.

### 3. Orchestrated Mode

An external scheduler or orchestration layer triggers work cycles and routes artifacts.

This can be added later through a separate adapter or orchestration layer.

## What Is Missing Right Now

The role contracts exist, but the runtime is incomplete because:
- the skills are not implemented yet
- there is no standard artifact directory in use
- there is no end-to-end example ticket
- the team has not been tested on a real task

## Minimum Viable Team

The team becomes operational when these exist:

1. `ticket-breakdown`
2. `context-package`
3. `qa-gate`
4. `interface-contract-design`
5. `test-surface-handoff`
6. `acceptance-criteria-test`
7. `rejection-report`

That is the minimum viable loop.

## Next Plan

1. Create the file conventions and directories.
2. Implement the first three PM-side skills.
3. Implement the two core Engineer skills.
4. Implement the two core QA skills.
5. Run one real ticket through the loop.
6. Refine the contracts based on failure points.
7. Decide later whether to add orchestration.
