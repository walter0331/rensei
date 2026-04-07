# T-027 Paperclip Offline Orchestrator Entrypoint

## Owner
PM

## Assignee
platform-engineer

## Goal
Provide one obvious offline command for generating the full Paperclip adapter pipeline.

## Scope
- Included: single offline orchestrator command
- Included: run generation plus validation in sequence
- Excluded: live apply by default

## Acceptance Criteria
1. The repo contains an offline orchestrator entrypoint.
2. Running the orchestrator generates the full offline Paperclip adapter pipeline.
3. The orchestrator preserves dry-run behavior for apply.
4. The command path is documented.
5. QA can verify the result by one local command.

## Status
closed
