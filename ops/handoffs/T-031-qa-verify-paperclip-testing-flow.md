# T-031 QA Handoff

## Verification Summary
- This ticket verifies implementation ticket `T-030`.
- QA outcome for this ticket is the gate record for `T-030`.
- PM closure is blocked until QA writes the report artifact.

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-031-qa-verify-paperclip-testing-flow.md`
  - `ops/tickets/T-030-paperclip-testing-flow-optimization.md`
  - `ops/handoffs/T-030-paperclip-testing-flow-optimization.md`
  - `ops/paperclip-auto-verification-workflow.md`
- Optional:
  - `adapters/paperclip/generated/codex-local/verification/verify-integration.report.json`
- Constraints:
  - QA validates acceptance criteria and contract behavior only.
  - QA does not expand scope beyond `T-030`.

### Outputs
- Required artifacts created:
  - `ops/qa/T-030-paperclip-testing-flow-optimization.md`
- Required output properties:
  - report outcome is explicit: `sign-off` or `rejection`
  - evidence ties to AC 1-5 and contract behavior from the `T-030` handoff

### Failure Behavior
- If evidence is incomplete or cannot be reproduced, QA must reject and record findings.
- If verification depends on missing context artifacts, QA must mark blocked reason explicitly in the report.

## Test Surface
- Acceptance criterion 1:
  - Validate `T-030` AC 1-5 against files and command evidence.
- Acceptance criterion 2:
  - Validate contract branches listed in `ops/handoffs/T-030-paperclip-testing-flow-optimization.md`.
- Acceptance criterion 3:
  - File QA report at `ops/qa/T-030-paperclip-testing-flow-optimization.md`.

Sample verification command:
- `bash adapters/paperclip/verify-integration.sh /Users/walterwork/work/rensei`

Expected outputs:
- `adapters/paperclip/generated/codex-local/verification/verify-integration.report.json`
- QA gate record at `ops/qa/T-030-paperclip-testing-flow-optimization.md`

Known limitations:
- Live apply checks are optional unless explicitly included in QA scope.

## Token Budget Note
- Not applicable for this ticket. This is a QA verification and gate-record ticket.

## Assumptions Log
- Assumed QA can execute the integrated verification command in current environment.
