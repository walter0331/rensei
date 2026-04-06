# T-017 Paperclip Org Seed Manifest

## Owner
PM

## Assignee
platform-engineer

## Goal
Generate a Paperclip-friendly org seed manifest that packages the current PM, platform-engineer, and QA roles as one inspectable team bundle instead of three isolated agent configs.

## Scope
- Included: add a generator that emits one org seed manifest for the current team
- Included: express reporting relationships, permissions, budgets, and runtime defaults in generated output
- Included: keep authored role/source assets in their current reusable-core locations
- Excluded: creating live Paperclip agents or calling Paperclip APIs
- Excluded: enabling autonomous heartbeat schedules by default

## Context Package
- `PAPERCLIP-ADAPTER.md`
- `RUNTIME-PACKAGING.md`
- `adapters/paperclip/`
- `agents/`
- Paperclip agent and hiring docs
- Constraint: generated manifest must stay clearly separate from authored role assets

## Acceptance Criteria
1. The repo contains a Paperclip org-seed generator for the current Codex-local team.
2. Running the generator produces one generated org seed manifest that includes PM, platform-engineer, and QA as a single team package.
3. The generated manifest records a valid Paperclip-style reporting tree for the current team shape and includes explicit permissions, budget, and runtime metadata per role.
4. The manifest references the previously generated `codex_local` bundle assets rather than replacing authored source files.
5. QA can verify the result by file inspection and one documented local generation command.

## Definition Of Done
- A first inspectable Paperclip org seed exists for the current team
- The generation path is documented and repeatable
- The output is consistent with the existing Codex-local Paperclip bundle

## Status
closed

## Notes
- Assumptions: PM is the current root manager for the generated Paperclip team package because the portable core defines PM as the coordinator across Engineer and QA.
- Escalations: if a live Paperclip company or real agent IDs become necessary, stop and return to PM.
