# T-017 Engineer Handoff

## Implementation Summary
- Extracted shared Paperclip role metadata into:
  - `adapters/paperclip/lib/role-metadata.sh`
- Updated the existing `codex_local` bundle generator to use the shared metadata library.
- Added a new org-seed generator:
  - `adapters/paperclip/gen-org-seed.sh`
- Ran the generator against the current repo workspace and produced:
  - `adapters/paperclip/generated/codex-local/org/agents.seed.json`
- The generated org seed packages PM, platform-engineer, and QA as one inspectable Paperclip team bundle with reporting relationships, budget defaults, permissions, and runtime metadata.

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-017-paperclip-org-seed-manifest.md`
  - `PAPERCLIP-ADAPTER.md`
  - `RUNTIME-PACKAGING.md`
  - `adapters/paperclip/gen-codex-local-bundle.sh`
  - `agents/pm/AGENTS.md`
  - `agents/platform-engineer/AGENTS.md`
  - `agents/qa/AGENTS.md`
- Required runtime reference:
  - official Paperclip agents and hiring docs
- Required command input:
  - an absolute workspace path argument
- Constraints:
  - generated org seed is packaging output only
  - no live Paperclip agent creation
  - no authored role rewrite
  - heartbeat scheduling remains disabled by default in generated runtime config

### Outputs
- Required artifacts created:
  - `adapters/paperclip/lib/role-metadata.sh`
  - `adapters/paperclip/gen-org-seed.sh`
  - `adapters/paperclip/generated/codex-local/org/agents.seed.json`
- Required output properties:
  - generated manifest includes all three current roles
  - generated manifest models PM as root and engineer/QA as direct reports
  - generated manifest includes permissions, budget, runtimeConfig, metadata, and references to generated adapter assets
  - generated manifest uses generated bundle paths instead of replacing authored source

### Failure Behavior
- If the generator emits only isolated role files and no unified team manifest, QA should reject the ticket.
- If the reporting tree is invalid or ambiguous, QA should reject the ticket.
- If heartbeat scheduling is enabled by default, QA should reject the ticket.
- If the manifest stops referencing generated Paperclip bundle assets, QA should reject the ticket.

## Files Changed
- `/adapters/paperclip/lib/role-metadata.sh`
- `/adapters/paperclip/gen-codex-local-bundle.sh`
- `/adapters/paperclip/gen-org-seed.sh`
- `/adapters/paperclip/generated/codex-local/org/agents.seed.json`

## Test Surface
- Acceptance criterion 1:
  - Verify the repo contains `adapters/paperclip/gen-org-seed.sh`.
- Acceptance criterion 2:
  - Run:
    - `bash adapters/paperclip/gen-org-seed.sh /Users/walterwork/work/rensei`
  - Verify the command produces `adapters/paperclip/generated/codex-local/org/agents.seed.json`.
- Acceptance criterion 3:
  - Inspect the generated manifest and verify:
    - `pm` has `reportsToRef: null`
    - `platform-engineer` and `qa` both report to `pm`
    - each role has `permissions`, `budgetMonthlyCents`, and `runtimeConfig`
    - schedule is disabled by default
- Acceptance criterion 4:
  - Verify the manifest points at the generated adapter assets in `adapters/paperclip/generated/codex-local/configs/` and `instructions/`.
- Acceptance criterion 5:
  - Verify the local generation command is documented and repeatable through file inspection and one command.

Sample inputs / reproduction steps:
- `bash adapters/paperclip/gen-org-seed.sh /Users/walterwork/work/rensei`

Expected outputs:
- one generated org seed manifest covering the current team
- references to generated `codex_local` bundle assets
- disabled-by-default runtime schedule metadata

Edge cases:
- missing one role in the team manifest
- ambiguous manager relationship
- runtime schedule accidentally enabled
- manifest points back to authored source instead of generated adapter assets

Known limitations:
- `reportsToRef` uses stable role references rather than live Paperclip agent IDs because this ticket does not provision a company.
- This ticket packages the current PM-led team shape only; it does not yet express a CEO or board layer.

## Token Budget Note
- Not applicable for this ticket. The deliverable is generated adapter packaging metadata.

## Assumptions Log
- Assumed the current Paperclip team package should mirror the portable-core coordination model with PM as root manager.
- Assumed disabled heartbeat schedules are the safest default until orchestration bridging is implemented.
