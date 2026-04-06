# T-016 Paperclip Codex Local Bundle

## Owner
PM

## Assignee
platform-engineer

## Goal
Implement the first Paperclip adapter output by generating a Paperclip-ready `codex_local` agent bundle for PM, Engineer, and QA from the current authored role assets.

## Scope
- Included: add a generator that emits Paperclip-compatible agent config JSON and instructions markdown for PM, platform-engineer, and QA
- Included: keep authored role/source assets in their current reusable-core locations
- Included: make the generated output inspectable without requiring a running Paperclip server
- Excluded: implementing Paperclip orchestration, budgets API integration, or task sync
- Excluded: moving the whole repo into final extracted layout

## Context Package
- `PAPERCLIP-ADAPTER.md`
- `RUNTIME-PACKAGING.md`
- `agents/`
- `scripts/gen-claude-agents.sh`
- Paperclip process adapter docs for `codex_local`
- Constraint: implement the packaging output only; do not absorb authorship into Paperclip-specific files

## Acceptance Criteria
1. The repo contains a Paperclip bundle generator for `codex_local` agents.
2. Running the generator produces per-role instructions files and per-role agent config JSON for PM, platform-engineer, and QA.
3. The generated configs use Paperclip-style `codex_local` adapter fields and point at generated instructions files plus a target workspace path.
4. The implementation keeps authored role contracts as inputs and treats the Paperclip bundle as generated output.
5. QA can verify the result by file inspection and one documented local generation command.

## Definition Of Done
- A first Paperclip packaging output exists for Codex-local agents
- The generation path is documented and repeatable
- The ticket is ready for QA once the generated bundle can be inspected without a live Paperclip instance

## Status
closed

## Notes
- Assumptions: `codex_local` is the right first adapter target because the current system is Codex-first and Paperclip officially supports local Codex adapters.
- Escalations: if implementing the bundle requires live Paperclip APIs or orchestration hooks, stop and return to PM.
