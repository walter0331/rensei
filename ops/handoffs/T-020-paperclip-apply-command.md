# T-020 Engineer Handoff

## Implementation Summary
- Added a guarded apply command:
  - `adapters/paperclip/apply-provisioning-plan.sh`
- The command defaults to dry-run and writes a preview file:
  - `adapters/paperclip/generated/codex-local/provisioning/apply-preview.json`
- Live apply is only enabled with:
  - `--apply`
  - `--base-url`
  - `--company-id`
  - `--api-token`
- In live mode the command creates agents in dependency order and records the result in:
  - `adapters/paperclip/generated/codex-local/provisioning/last-apply.json`

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-020-paperclip-apply-command.md`
  - `adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`
- Optional:
  - `--base-url`
  - `--company-id`
  - `--api-token`
- Constraints:
  - dry-run by default
  - live apply requires explicit `--apply`
  - manager refs resolve only from earlier create responses

### Outputs
- Required artifacts created:
  - `adapters/paperclip/apply-provisioning-plan.sh`
  - `adapters/paperclip/generated/codex-local/provisioning/apply-preview.json`
- Optional live output:
  - `adapters/paperclip/generated/codex-local/provisioning/last-apply.json`
- Required output properties:
  - dry-run preview works without live API access
  - live mode uses `POST /api/companies/{companyId}/agents`
  - live mode records created agent IDs for downstream reference resolution

### Failure Behavior
- If the command performs live API writes without `--apply`, QA should reject the ticket.
- If apply mode runs without required company context, QA should reject the ticket.
- If the command ignores dependency order, QA should reject the ticket.

## Files Changed
- `/adapters/paperclip/apply-provisioning-plan.sh`
- `/adapters/paperclip/generated/codex-local/provisioning/apply-preview.json`
- `/adapters/paperclip/README.md`

## Test Surface
- Acceptance criterion 1:
  - Verify the repo contains `adapters/paperclip/apply-provisioning-plan.sh`.
- Acceptance criterion 2:
  - Run:
    - `bash adapters/paperclip/apply-provisioning-plan.sh`
  - Verify the command produces `apply-preview.json`.
- Acceptance criterion 3:
  - Inspect the preview and verify PM is created before engineer and QA, and the child request bodies still contain resolved manager placeholders only after PM.
- Acceptance criterion 4:
  - Verify the command requires explicit `--apply` for live mode and required company context flags in apply mode.
- Acceptance criterion 5:
  - Verify the documented command path exists in `adapters/paperclip/README.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a guarded provisioning apply command.

## Assumptions Log
- Assumed a board or privileged token can be used for the direct create-agent API path during live apply.
- Assumed dry-run preview is the correct default safety behavior for this repo.
