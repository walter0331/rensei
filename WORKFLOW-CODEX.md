# Rensei Workflow In Codex

## Purpose

This document explains how the canonical Rensei workflow is executed in the Codex runtime.

Use the canonical semantics from [WORKFLOW.md](/Users/walterwork/work/rensei/WORKFLOW.md) first.
This file defines only the Codex-specific transport and enforcement points.

## Runtime Model

Codex execution is file-based.

State is represented by repository artifacts:

- `ops/tickets/`
- `ops/handoffs/`
- `ops/qa/`

## Codex Ticket Transport

PM creates a ticket file:

- `ops/tickets/<ticket-id>.md`

That file is the canonical ticket transport for Codex.

## Codex Engineer Handoff Transport

Engineer publishes a handoff file:

- `ops/handoffs/<ticket-id>.md`

In Codex, handoff completion means:

- the handoff file exists
- it contains the required handoff sections
- PM or QA can inspect it directly in the repo

## Codex QA Activation Rule

QA becomes actionable when:

- the ticket exists in `ops/tickets/`
- the handoff exists in `ops/handoffs/`

If QA checks early and the handoff does not exist:

- QA records a blocked or rejection outcome
- PM must reroute once the handoff exists

Because Codex is file-based, QA may also be reactivated by direct file inspection in the same workspace.

## Codex QA Output Transport

QA writes:

- `ops/qa/<ticket-id>.md`

That file is the sign-off or rejection artifact.

## Codex PM Closure Gate

PM may mark a Codex ticket closed only when:

- the ticket file reflects QA-complete state
- the QA report exists
- the QA report contains explicit sign-off

Codex closure is therefore enforced by artifact presence and artifact content.

## Codex Strengths

Codex is strong at:

- explicit artifact inspection
- shared workspace context
- deterministic file contracts

This means Codex can tolerate more file-based workflow than Paperclip can.

## Codex Weaknesses

Codex does not natively provide:

- issue routing
- automatic wakeups
- company state
- status-transition automation

So PM or the coordinating agent must still drive reroutes explicitly.

## Codex Recommended Enforcement Points

1. PM must create a ticket before Engineer starts.
2. Engineer must write `ops/handoffs/<ticket-id>.md` before declaring completion.
3. QA must not sign off without both ticket and handoff.
4. PM must not close without `ops/qa/<ticket-id>.md` sign-off.

## Codex Non-Goal

Do not try to make Codex pretend to be a full control plane.

The goal in Codex is:

- clear files
- clear handoffs
- clear QA gate

not automatic runtime orchestration.
