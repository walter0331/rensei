# Rensei Workflow In Paperclip

## Purpose

This document explains how the canonical Rensei workflow should execute inside Paperclip.

Use the canonical semantics from [WORKFLOW.md](/Users/walterwork/work/rensei/WORKFLOW.md) first.
This file defines the Paperclip-specific transport and enforcement points.

## Runtime Model

Paperclip execution is issue-based.

State is represented by:

- issues
- assignments
- comments
- status transitions
- routing actions

Paperclip should preserve the Rensei workflow meaning, not replace it.

## Paperclip Ticket Transport

In Paperclip, a ticket is represented by one or more issues.

Typical structure:

- PM tracking issue
- Engineer execution issue
- QA verification issue

The exact issue tree may vary, but the workflow meaning must remain:

- PM routes
- Engineer hands off
- QA verifies

## Paperclip Engineer Handoff Transport

In Paperclip, an engineer handoff may be rendered as:

- a structured issue comment
- a linked artifact
- another explicit execution artifact

The important rule is:

- handoff completion must be treated as a workflow event
- not just as markdown content

## Paperclip QA Activation Rule

Paperclip requires an explicit activation rule after handoff arrival.

Handoff completion should trigger one or more of:

- QA issue becomes actionable again
- QA issue status changes from `blocked` to `todo` or `in_review`
- QA agent is explicitly mentioned or rerouted
- PM tracking issue records the QA gate as active

Without one of these, the runtime is preserving content but losing workflow semantics.

## Paperclip PM Closure Gate

PM may not treat implementation as complete just because the engineer posted a handoff comment.

Paperclip closure should require:

- linked QA issue exists
- QA sign-off comment exists
- PM tracking issue reflects QA-complete state

This should be enforced as a runtime rule, not left to memory.

## Paperclip Problem Observed In `project rensei`

Observed live failure:

- QA blocked before handoff existed
- engineer later posted a full handoff
- no automatic Paperclip-native QA reactivation occurred
- PM had to manually reroute QA later

So the current failure mode is:

- handoff content is present
- handoff-triggered workflow transition is missing

## Paperclip Required Enforcement Points

Minimum Paperclip enforcement points should be:

1. Engineer handoff complete:
   - must include explicit QA-ticket link or target
2. QA activation:
   - must be re-triggered when the handoff arrives
3. PM closure gate:
   - implementation and parent issues cannot be treated as done without QA sign-off

## Paperclip Recommended Trigger Model

The adapter should eventually define a canonical trigger for:

- engineer handoff complete
- QA activation
- PM closure gate

Good examples of trigger forms:

- status transition rule
- PM reroute rule
- explicit QA mention rule
- linked QA sign-off guard

The exact mechanism can change.
The enforcement requirement should not.

## Paperclip Warning

Do not assume that reusing a Rensei handoff template inside a comment is sufficient.

Paperclip needs:

- content
- routing
- state transition

If only content is carried over, the downstream workflow will break.

## Paperclip Non-Goal

Do not fork the meaning of PM, Engineer, or QA just because the runtime is different.

The runtime should translate the workflow.
It should not redefine it.
