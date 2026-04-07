# T-019 Engineer Handoff

## Implementation Summary
- Added a provisioning payload generator:
  - `adapters/paperclip/gen-provisioning-payloads.sh`
- Added README guidance for the provisioning step in:
  - `adapters/paperclip/README.md`
- Ran the generator against the current org seed and produced:
  - `adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`
- The generated plan expands the current PM, platform-engineer, and QA team into ordered Paperclip create-agent operations using explicit reference placeholders for manager IDs.

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-019-paperclip-provisioning-payloads.md`
  - `adapters/paperclip/generated/codex-local/org/agents.seed.json`
  - `PAPERCLIP-ADAPTER.md`
  - official Paperclip hiring docs
- Constraints:
  - offline generation only
  - no live company lookup
  - no live API write
  - manager relationships must remain explicit and reviewable

### Outputs
- Required artifacts created:
  - `adapters/paperclip/gen-provisioning-payloads.sh`
  - `adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`
- Required output properties:
  - ordered create-agent operations
  - `POST /api/companies/{companyId}/agents` endpoint template
  - `{{refs.<ref>.id}}` placeholders for manager IDs when needed
  - request bodies retain adapter config references and generated asset paths

### Failure Behavior
- If the generator needs a live company ID to run, QA should reject the ticket.
- If the plan invents manager IDs instead of using references, QA should reject the ticket.
- If the plan is unordered or missing one current role, QA should reject the ticket.

## Files Changed
- `/adapters/paperclip/gen-provisioning-payloads.sh`
- `/adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`
- `/adapters/paperclip/README.md`

## Test Surface
- Acceptance criterion 1:
  - Verify the repo contains `adapters/paperclip/gen-provisioning-payloads.sh`.
- Acceptance criterion 2:
  - Run:
    - `bash adapters/paperclip/gen-provisioning-payloads.sh`
  - Verify the command produces `adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`.
- Acceptance criterion 3:
  - Inspect the plan and verify:
    - it contains operations for `pm`, `platform-engineer`, and `qa`
    - PM is ordered before the two direct reports
    - child agents use `{{refs.pm.id}}` for `reportsTo`
    - endpoint template is `POST /api/companies/{companyId}/agents`
- Acceptance criterion 4:
  - Verify the plan preserves adapter references via request body fields and does not rewrite `agents/`.
- Acceptance criterion 5:
  - Verify the local generation command is documented in `adapters/paperclip/README.md`.

## Token Budget Note
- Not applicable for this ticket. The deliverable is generated provisioning metadata.

## Assumptions Log
- Assumed board-direct creation payloads are the best first provisioning artifact because they match Paperclip's documented direct-hire flow and avoid live manager-agent dependencies.
