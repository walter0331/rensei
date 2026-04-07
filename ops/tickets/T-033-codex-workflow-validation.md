# T-033 Codex Workflow Validation

## Owner
PM

## Assignee
platform-engineer

## Goal
Validate that the new canonical workflow docs can drive one complete PM -> Engineer -> QA cycle inside the Codex file-based runtime.

## Scope
- Included: run one end-to-end pilot using `WORKFLOW.md`, `WORKFLOW-CODEX.md`, and the existing `ops/` artifact flow
- Included: produce one validation report that states whether the workflow is usable as written in Codex
- Included: identify any gaps that are small enough to capture as follow-up work instead of broad refactors
- Excluded: changing Paperclip behavior
- Excluded: changing role contracts unless the workflow docs are contradictory

## Context Package
- `/Users/walterwork/work/rensei/WORKFLOW.md`
- `/Users/walterwork/work/rensei/WORKFLOW-CODEX.md`
- `/Users/walterwork/work/rensei/ops/templates/ticket-template.md`
- `/Users/walterwork/work/rensei/ops/templates/engineer-handoff-template.md`
- `/Users/walterwork/work/rensei/ops/templates/qa-report-template.md`
- Constraint: validate the workflow by artifact execution, not by adding automation

## Acceptance Criteria
1. The repo contains a completed Codex-native ticket, handoff, and QA report for this validation cycle.
2. The repo contains a validation report that states whether the workflow docs were sufficient to complete the cycle without hidden runtime assumptions.
3. The validation report identifies any gaps as explicit follow-up items rather than silent fixes.
4. QA can verify the cycle by file inspection alone.

## Definition Of Done
- Engineer handoff is complete and QA-reviewable
- QA report contains an explicit sign-off or rejection
- The ticket can be closed based on the resulting artifacts

## Status
closed

## Notes
- Assumptions: the best Codex test is a file-based pilot using the docs themselves as the subject under test
- Escalations: none
