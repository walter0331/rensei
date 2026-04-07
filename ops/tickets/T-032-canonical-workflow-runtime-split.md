# T-032 Canonical Workflow And Runtime Split

## Owner
PM

## Assignee
platform-engineer

## Goal
Define one canonical Rensei workflow specification and split its execution rules cleanly between Codex and Paperclip runtimes so handoffs, QA gates, and closure rules are portable without assuming identical runtime behavior.

## Scope
- Included: define the shared workflow semantics for `PM -> Engineer -> QA`
- Included: decide whether the canonical source should be a `workflow.md` artifact, one or more skills, or both
- Included: define a Codex execution layer for file-based tickets, handoffs, and QA reports
- Included: define a Paperclip execution layer for issues, comments, assignments, reroutes, and closure gates
- Included: identify which handoff sections are semantically shared and which runtime triggers are adapter-specific
- Excluded: implementing the new workflow bridge behavior
- Excluded: rewriting role contracts unless a conflict is found

## Issue
The current system has one portable team concept but two different runtime environments:

- Codex uses repo files and explicit artifacts
- Paperclip uses issues, comments, assignments, and status transitions

Today the shared meaning is not explicit enough.
Rensei handoff content is being reused inside Paperclip, but the downstream Paperclip execution rules are not fully defined or enforced.

That creates ambiguity about:

- what the canonical workflow actually is
- what counts as handoff completion
- what should trigger QA pickup
- what PM must enforce before closure
- which parts are shared semantics vs. runtime-specific transport

## Questions To Answer
1. Should Rensei define a canonical `workflow.md` as the source of truth for team semantics?
2. Which parts of the workflow should also become skills instead of living only in docs?
3. What is the minimum shared handoff contract that both Codex and Paperclip should preserve?
4. Which behaviors must be split into:
   - Codex workflow execution
   - Paperclip workflow execution
5. What is the canonical Paperclip-native trigger for:
   - engineer handoff complete
   - QA activation
   - PM closure gate

## Desired Outcome
Rensei should have:

- one canonical workflow definition
- one clear Codex execution model
- one clear Paperclip execution model
- an explicit statement of what is shared and what is runtime-specific

This should make it obvious how to:

- preserve handoff meaning across runtimes
- avoid mixing repo-native artifacts with missing runtime triggers
- implement future adapter behavior without guessing

## Acceptance Criteria
1. The repo contains a draft canonical workflow artifact or equivalent workflow source-of-truth proposal.
2. The draft explicitly separates:
   - shared workflow semantics
   - Codex execution rules
   - Paperclip execution rules
3. The draft identifies the minimum shared handoff contract across runtimes.
4. The draft identifies the Paperclip-specific trigger or enforcement points required so QA and PM can reliably pick up after engineer completion.
5. The draft recommends whether this should live as:
   - `workflow.md`
   - workflow skills
   - or a combination
6. QA can review the result by file inspection alone.

## Definition Of Done
- The canonical workflow split is described clearly
- Runtime-specific differences are explicit
- The handoff problem is framed as a workflow/runtime issue rather than just a formatting issue
- The next implementation ticket can be opened without ambiguity

## Status
ready-for-qa

## Notes
- This ticket is intended to answer the workflow-design question before any further adapter code changes.
- The likely end state is a shared workflow definition plus separate Codex and Paperclip execution layers.
- Draft artifacts created:
  - `/Users/walterwork/work/rensei/WORKFLOW.md`
  - `/Users/walterwork/work/rensei/WORKFLOW-CODEX.md`
  - `/Users/walterwork/work/rensei/WORKFLOW-PAPERCLIP.md`
