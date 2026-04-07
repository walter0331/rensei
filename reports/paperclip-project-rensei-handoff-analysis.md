# Paperclip Org Analysis: `project rensei` Handoff Flow

Date: 2026-04-07

## Scope

This report analyzes the live local Paperclip org for the `rensei` company and the project `project rensei`.

Goal:

- inspect the current Paperclip issues through the local API
- determine why PM and QA did not pick up the engineer completion flow automatically
- determine whether the root problem is "Rensei handoff shape" vs. "missing Paperclip-native orchestration trigger"

No code changes are proposed in this report.

## Sources Checked

Live Paperclip API:

- `GET /api/companies/3778cbc5-d643-46ff-831a-91bf32d57eb2/projects`
- `GET /api/companies/3778cbc5-d643-46ff-831a-91bf32d57eb2/issues`
- `GET /api/issues/ac85aedb-1d2f-4717-8a38-33022023af79/comments`
- `GET /api/issues/3bdc1e73-ff3a-4b7e-9486-75b8b572ebba/comments`
- `GET /api/issues/0e83f778-b75b-413b-b6cd-7f045ba0586e/comments`

Repo artifacts:

- [adapters/paperclip/python/generate_issue_sync.py](/Users/walterwork/work/rensei/adapters/paperclip/python/generate_issue_sync.py)
- [adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json](/Users/walterwork/work/rensei/adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json)
- [agents/pm/AGENTS.md](/Users/walterwork/work/rensei/agents/pm/AGENTS.md)
- [agents/platform-engineer/AGENTS.md](/Users/walterwork/work/rensei/agents/platform-engineer/AGENTS.md)
- [agents/qa/AGENTS.md](/Users/walterwork/work/rensei/agents/qa/AGENTS.md)

## Project Confirmed

The relevant Paperclip project is:

- project name: `project rensei`
- project id: `85b69f69-4ae6-452a-b0e3-6732c92b69e8`
- workspace cwd: `/Users/walterwork/work/rensei`

## Relevant Live Issues

The observed execution chain is:

- `REN-9` / issue id `5f405b93-087e-4947-b7be-404bff419daf`
  - parent PM tracking / main project ticket
- `REN-10` / issue id `ac85aedb-1d2f-4717-8a38-33022023af79`
  - engineer execution ticket
- `REN-11` / issue id `3bdc1e73-ff3a-4b7e-9486-75b8b572ebba`
  - QA verification ticket
- `REN-13` / issue id `0e83f778-b75b-413b-b6cd-7f045ba0586e`
  - PM root-cause follow-up

## What Happened

### Timeline

From live issue comments:

1. PM routed engineer and QA work under the `REN-9` cycle.
2. QA blocked `REN-11` at `2026-04-07T07:08:37Z` because the required engineer handoff artifacts were missing.
3. Engineer later posted a full handoff comment on `REN-10` at `2026-04-07T07:26:20Z`.
4. After that handoff arrived, no automatic Paperclip-side trigger reactivated QA.
5. Board escalated on `REN-10` at `2026-04-07T07:36:16Z`.
6. CEO and PM then manually repaired the flow:
   - PM reactivated `REN-11`
   - PM linked the engineer handoff explicitly
   - QA ran verification and signed off

### Evidence

Engineer handoff existed:

- `REN-10` comment `c47006ba-97dc-4cb7-9c51-e991ab8be262`

QA blocked because no handoff was available at the time:

- `REN-11` comment `e324c60e-39d1-4e40-a53d-e1f5d97f0e2b`

PM later had to re-route QA explicitly:

- `REN-11` comment `fd56d071-af3a-46a8-89a5-ebac28a37728`

PM root-cause report already states the same failure mode:

- `REN-13` comment `b5557070-0262-481b-adab-42b8ec079d91`

## Main Finding

The primary failure was not that the engineer failed to produce a handoff.

The primary failure was:

- the engineer handoff was posted in a Rensei-style structured comment
- QA had already blocked earlier
- no Paperclip-native re-trigger happened when the handoff arrived
- PM had no enforced same-cycle orchestration step to reactivate QA automatically

So the failure is best described as:

- **orchestration gap first**
- **handoff-shape mismatch second**

## Why The Current Flow Breaks

### 1. Rensei handoff semantics are being embedded into comments, not into a Paperclip-native state machine

The live engineer handoff on `REN-10` is a Rensei-style handoff:

- `Implementation`
- `Interface Contract`
- `Acceptance Criteria Evidence`
- `Test Surface For QA`
- `Assumptions Log`

That structure is good as content.
But in the live Paperclip flow, it is just a comment.

There is no native execution rule saying:

- "new engineer handoff comment detected"
- "QA ticket becomes actionable again"
- "PM gate advances to QA-review state automatically"

So the handoff content exists, but the runtime meaning is not encoded.

### 2. QA is waiting for explicit routing, not passively polling sibling issues

The QA contract in [agents/qa/AGENTS.md](/Users/walterwork/work/rensei/agents/qa/AGENTS.md) says QA should not begin without:

- PM acceptance criteria
- engineer test surface

In the live Paperclip execution, QA blocked when that input was absent.
After that, nothing in the current system forced QA to re-check `REN-10` automatically.

The later QA pickup only happened after PM posted an explicit reroute comment in `REN-11`.

So the runtime expectation today is:

- QA responds to explicit PM routing
- not to ambient cross-issue handoff discovery

### 3. PM contract requires QA gates, but does not yet enforce a Paperclip-native trigger on handoff arrival

The PM contract in [agents/pm/AGENTS.md](/Users/walterwork/work/rensei/agents/pm/AGENTS.md) correctly says:

- PM closes only after QA sign-off

But it does not give a live Paperclip-specific enforcement mechanism such as:

- when engineer handoff comment lands, PM must immediately reopen or reroute QA
- implementation issue cannot be treated as complete until QA ticket is explicitly reactivated
- parent issue cannot advance without linked QA sign-off

PM later described exactly this gap in `REN-13`.

### 4. The current workflow bridge is comment-oriented, not orchestration-oriented

The generated workflow bridge in [adapters/paperclip/python/generate_issue_sync.py](/Users/walterwork/work/rensei/adapters/paperclip/python/generate_issue_sync.py) does this:

- creates Paperclip issues from tickets
- appends engineer handoffs as comments
- appends QA reports as comments

It does **not** do any of the following:

- reopen or reroute QA when a handoff arrives
- mention the QA agent automatically
- transition implementation issues into a QA-gated state
- enforce parent closure guards based on linked QA sign-off

That means the current bridge preserves Rensei artifact content, but not the full execution semantics.

### 5. The live project issues are Paperclip-native tickets, but the handoff model is still repo-native

The `project rensei` issues `REN-9`, `REN-10`, and `REN-11` are clearly Paperclip-native issues.

But the execution artifacts being exchanged are still Rensei-style handoff payloads expressed as markdown comments.

That hybrid model can work, but only if the adapter adds the missing trigger layer.
Right now it does not.

## Answer To The Question

### Are the Paperclip agents using Rensei handoffs instead of Paperclip handoffs?

Yes, functionally they are.

The engineer completion payload is a Rensei handoff shape rendered into a Paperclip issue comment.
It is not a Paperclip-native handoff object or a runtime transition with built-in downstream activation.

### Is that alone why QA and PM did not pick up?

Not by itself.

The more precise answer is:

- the handoff shape is repo-native
- the Paperclip runtime was missing the trigger logic that interprets that handoff arrival as a QA activation event

So the deeper problem is not just "wrong markdown format."
It is:

- **handoff content exists**
- **handoff state transition does not**

## Facts That Support This Conclusion

1. QA blocked correctly when no handoff existed.
2. Engineer later posted a full handoff comment with all required sections.
3. QA still did not run until PM explicitly reactivated the QA issue.
4. PM's own root-cause report says the missing step was rerouting QA after handoff arrival.
5. The repo's current Paperclip workflow generator only syncs comments; it does not automate status transitions or routing.

## Secondary Observations

### The current live flow depends on explicit mentions and PM comments

The successful recovery happened only after PM added a clear QA trigger comment with direct links.

That means the effective live Paperclip contract is currently:

- handoff comment alone is insufficient
- PM reroute comment is required

### The status model is only partially encoded

The live issues show:

- implementation issue moved to `in_review`
- QA issue moved from blocked to active

But those transitions were manual orchestration decisions, not automatic consequences of the handoff artifact.

### The repo already contains the right diagnosis

`REN-13` already identifies the process and tooling gap accurately.
This report confirms that diagnosis using the live API and ties it to the current adapter implementation.

## Conclusion

The current `project rensei` Paperclip org is mixing:

- Paperclip-native issue execution
- Rensei-native handoff artifacts

That hybrid setup is currently missing the adapter behavior that turns:

- engineer handoff arrival

into:

- QA activation
- PM gate enforcement
- reliable downstream pickup

So the current failure is not simply "the handoff text is wrong."
It is:

- the runtime still treats the handoff as content only
- not as an orchestration event

## Most Important Product Gap

The adapter currently preserves artifact structure, but it does not yet preserve workflow semantics.

That is the core reason PM and QA did not pick up automatically.

## No-Code Recommendation Direction

Before changing code, the next design question should be:

- what is the canonical Paperclip-native trigger for "engineer handoff complete"?

Possible directions to evaluate later:

- PM reroute comment as a mandatory enforced step
- explicit QA mention/assignment transition on handoff completion
- status transition rule from implementation -> QA-ready
- closure guard requiring linked QA sign-off before PM or engineer completion states

This report does not choose one yet.
It only establishes the current live failure mode.
