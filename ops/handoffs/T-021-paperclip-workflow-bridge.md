# T-021 Engineer Handoff

## Implementation Summary
- Added a workflow bridge generator:
  - `adapters/paperclip/gen-issue-sync-plan.sh`
- The generator reads:
  - `ops/tickets/`
  - `ops/handoffs/`
  - `ops/qa/`
- It produces a Paperclip issue sync plan at:
  - `adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json`
- The plan creates issues from ticket artifacts and appends engineer handoffs and QA reports as comments.

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/`
  - `ops/handoffs/`
  - `ops/qa/`
  - `ops/tickets/T-021-paperclip-workflow-bridge.md`
- Constraints:
  - preserve PM -> Engineer -> QA semantics
  - do not mutate source artifacts
  - use placeholder agent and issue IDs for later live resolution

### Outputs
- Required artifacts created:
  - `adapters/paperclip/gen-issue-sync-plan.sh`
  - `adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json`
- Required output properties:
  - issue create operations for repo tickets
  - issue comment operations for handoffs and QA reports when present
  - assignee placeholders of the form `{{agents.<ref>.id}}`
  - comment endpoints of the form `POST /api/issues/{{issues.<ticket>.id}}/comments`

### Failure Behavior
- If the generator ignores repo tickets, QA should reject the ticket.
- If handoff or QA artifacts are not bridged as comments when present, QA should reject the ticket.
- If the generator rewrites source artifacts, QA should reject the ticket.

## Files Changed
- `/adapters/paperclip/gen-issue-sync-plan.sh`
- `/adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json`
- `/adapters/paperclip/README.md`

## Test Surface
- Acceptance criterion 1:
  - Verify the repo contains `adapters/paperclip/gen-issue-sync-plan.sh`.
- Acceptance criterion 2:
  - Run:
    - `bash adapters/paperclip/gen-issue-sync-plan.sh`
  - Verify the command produces `issues.sync-plan.json`.
- Acceptance criterion 3:
  - Inspect the plan and verify ticket operations exist for current `ops/tickets/` entries with Paperclip issue create endpoints.
- Acceptance criterion 4:
  - Verify engineer handoffs and QA reports appear as comment operations when corresponding files exist.
- Acceptance criterion 5:
  - Verify the command path is documented in `adapters/paperclip/README.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a workflow bridge plan.

## Assumptions Log
- Assumed current repo ticket markdown is the right source for first-pass Paperclip issue creation.
- Assumed syncing handoff and QA artifacts as comments is the simplest faithful mapping of the current workflow.
