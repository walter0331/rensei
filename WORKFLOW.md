# Rensei Workflow

## Purpose

This document defines the canonical Rensei workflow semantics.

It is runtime-neutral.
It defines what the team means by:

- ticket creation
- engineer handoff completion
- QA activation
- QA sign-off or rejection
- PM closure

It does not define the transport or execution mechanics for a specific runtime.

Those live in:

- [WORKFLOW-CODEX.md](/Users/walterwork/work/rensei/WORKFLOW-CODEX.md)
- [WORKFLOW-PAPERCLIP.md](/Users/walterwork/work/rensei/WORKFLOW-PAPERCLIP.md)

## Team Shape

The canonical team shape is:

- PM
- Engineer
- QA

Role meaning is stable across runtimes.
Only the execution mechanics change.

## Canonical Flow

The default sequence is:

1. PM defines a ticket.
2. Engineer implements against that ticket.
3. Engineer publishes a handoff.
4. QA verifies against the original acceptance criteria and the engineer handoff.
5. PM closes or reroutes based on QA outcome.

No ticket is complete until QA has either:

- signed off, or
- rejected with findings routed back through PM

## Shared Workflow Semantics

### 1. Ticket

A ticket is valid only when it contains:

- owner
- assignee
- goal
- scope
- context package
- acceptance criteria
- definition of done
- current status

### 2. Engineer Handoff

An engineer handoff is complete only when it contains:

- implementation summary
- interface contract
  - inputs
  - outputs
  - failure behavior
- files changed or affected surfaces
- QA test surface
  - reproduction steps
  - expected outcomes
  - edge cases
- token budget note when relevant
- assumptions log

Handoff completion is a workflow event, not just a document existing somewhere.

### 3. QA Activation

QA may begin only when both are present:

- PM acceptance criteria
- engineer handoff with test surface

If QA starts before the handoff exists, QA should block and return the missing-input reason.

When the handoff arrives later, the runtime must make QA actionable again.

### 4. QA Output

QA delivers one of:

- sign-off
- rejection

Both are first-class outputs.

Each QA output must include:

- ticket identity
- acceptance criteria result per criterion
- contract verification result
- edge cases tested
- findings, if any
- explicit decision

### 5. PM Closure Gate

PM may close a ticket only when:

- QA sign-off exists
- no open blocker remains
- no unapproved scope expansion occurred

If QA rejects:

- PM must reroute rework explicitly
- Engineer does not self-reopen scope silently

## Shared Status Semantics

The canonical status meanings are:

- `open`
  - ticket exists but work has not started
- `in-progress`
  - current assignee is actively working
- `blocked`
  - required input or condition is missing
- `ready-for-qa`
  - engineer handoff is complete and QA may execute
- `in-review`
  - QA is actively verifying
- `done`
  - QA approved and PM may close or has closed
- `rejected`
  - QA found blocking issues and work must be rerouted through PM

Individual runtimes may map these to local status models, but the meaning should stay stable.

## Shared Handoff Contract

The minimum shared handoff contract across runtimes is:

1. Ticket reference
2. Implementation summary
3. Interface contract
4. QA test surface
5. Assumptions log
6. Explicit handoff-complete signal

The shared contract is semantic, not transport-specific.

For example:

- in Codex, it may be a file in `ops/handoffs/`
- in Paperclip, it may be a structured issue comment or another issue artifact

## Shared QA Gate Rule

The QA gate is the most important invariant in the workflow.

Rules:

- Engineer cannot self-approve
- PM cannot close before QA sign-off
- QA does not patch implementation
- QA activation must happen after handoff completion
- blocked QA must be reactivated when the missing handoff arrives

## Shared Closure Rule

The closure rule is:

- engineer completion is not ticket completion
- QA sign-off is required for completion
- PM closure is an explicit final step, not an implied side effect

## Runtime Split

This document is intentionally not enough to execute the workflow by itself.

Execution rules are split by runtime:

- [WORKFLOW-CODEX.md](/Users/walterwork/work/rensei/WORKFLOW-CODEX.md)
  - file-based execution
- [WORKFLOW-PAPERCLIP.md](/Users/walterwork/work/rensei/WORKFLOW-PAPERCLIP.md)
  - issue/comment/status-based execution

## Recommended Skill Split

This workflow should not live only as prose forever.

Recommended later skill split:

- shared workflow understanding stays in `WORKFLOW.md`
- Codex execution becomes a runtime skill or runtime doc
- Paperclip execution becomes a runtime skill or runtime doc

Suggested future skills:

- `rensei-workflow-codex`
- `rensei-workflow-paperclip`
- `paperclip-qa-reactivation`
- `pm-closure-gate`

## Main Design Rule

Preserve one workflow meaning.
Allow different runtimes to carry that meaning differently.

Do not fork the team semantics just because the runtime transport changes.
