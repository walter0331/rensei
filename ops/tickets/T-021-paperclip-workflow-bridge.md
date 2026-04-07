# T-021 Paperclip Workflow Bridge

## Owner
PM

## Assignee
platform-engineer

## Goal
Map the current ticket, handoff, and QA artifact model into Paperclip task objects so the Paperclip org can operate on the same workflow semantics as the Codex-first core.

## Scope
- Included: define or implement artifact-to-task translation
- Included: preserve PM -> Engineer -> QA semantics
- Excluded: changing the authored core workflow semantics

## Acceptance Criteria
1. The repo contains a workflow bridge generator for the current `ops/` artifact model.
2. Running the generator produces a Paperclip issue sync plan from current tickets.
3. The plan maps ticket assignees to Paperclip agent placeholders and maps ticket statuses into valid Paperclip issue statuses.
4. The plan appends engineer handoffs and QA reports as issue comment operations when corresponding artifacts exist.
5. QA can verify the result by file inspection and one documented local generation command.

## Status
closed

## Notes
- Depends on `T-020` or equivalent live provisioning path.
