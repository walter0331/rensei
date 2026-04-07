# T-020 Paperclip Apply Command

## Owner
PM

## Assignee
platform-engineer

## Goal
Apply the generated provisioning plan to a real Paperclip company with a guarded, approval-required command.

## Scope
- Included: define a safe apply path from provisioning plan to live Paperclip API
- Included: require explicit company context and approval
- Excluded: autonomous provisioning without human confirmation

## Acceptance Criteria
1. The repo contains a guarded apply command for the current provisioning plan.
2. Running the command without `--apply` produces an inspectable dry-run preview and does not make live API calls.
3. Running the command in apply mode requires explicit company context and API token inputs.
4. The apply path preserves provisioning dependency order and records create results for ref resolution.
5. QA can verify the result by file inspection and one documented dry-run command.

## Status
closed

## Notes
- Depends on `T-019`.
- Must keep live API writes separate from offline plan generation.
