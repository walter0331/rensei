# T-019 Paperclip Provisioning Payloads

## Owner
PM

## Assignee
platform-engineer

## Goal
Generate inspectable Paperclip agent-creation payloads from the current org seed so the current team can be provisioned later without manually rewriting configs.

## Scope
- Included: add a generator that transforms the org seed into ordered create-agent operations
- Included: emit offline payloads for board-direct Paperclip agent creation
- Included: preserve manager relationships through explicit reference placeholders
- Excluded: live Paperclip API calls
- Excluded: workflow/task synchronization

## Context Package
- `adapters/paperclip/generated/codex-local/org/agents.seed.json`
- `PAPERCLIP-ADAPTER.md`
- `adapters/paperclip/README.md`
- Paperclip hiring docs
- Constraint: output must remain inspectable and safe for review before any live provisioning step

## Acceptance Criteria
1. The repo contains a provisioning payload generator that reads the current Paperclip org seed.
2. Running the generator produces an ordered create-agent plan for PM, platform-engineer, and QA.
3. The generated plan uses the Paperclip create-agent endpoint template and preserves manager dependencies through explicit reference placeholders rather than fake IDs.
4. The plan references the generated Paperclip adapter assets indirectly through the request body and does not rewrite authored role files.
5. QA can verify the result by file inspection and one documented local generation command.

## Definition Of Done
- A first inspectable provisioning plan exists for the current Paperclip team package
- The plan is ordered and dependency-aware
- The output is ready for a later apply step

## Status
closed

## Notes
- Assumptions: board-direct hire is the correct first provisioning path because it produces clean create-agent payloads without needing a running manager agent.
- Escalations: if the generator requires a live Paperclip company or API token, stop and return to PM.
