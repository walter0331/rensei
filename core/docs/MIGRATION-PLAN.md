# Core Asset Extraction Plan

## Purpose

This document defines the lowest-risk migration path for extracting the current Codex-first implementation into a clearer reusable core while preserving working behavior.

It follows [ARCHITECTURE.md](./ARCHITECTURE.md) and keeps the sequence:

1. extract common pieces
2. stabilize core boundaries
3. add runtime adapters later
4. add Paperclip support only after those boundaries are real

## Extraction Buckets

The current repo assets fall into five buckets:

1. keep in place for now as reusable core
2. keep in place for now as generated project state
3. normalize before any move
4. move later into clearer reusable-core boundaries
5. defer to future adapter phase

## Bucket 1: Keep In Place For Now As Reusable Core

These assets already behave like reusable core and should not be moved yet.

### Runtime contract and architecture

- `CODEX-TEAM.md`
- `ARCHITECTURE.md`
- `PIVOT.md`

### Role packages

- `agents/pm/AGENTS.md`
- `agents/pm/SOUL.md`
- `agents/pm/CLAUDE.md`
- `agents/platform-engineer/AGENTS.md`
- `agents/platform-engineer/SOUL.md`
- `agents/platform-engineer/CLAUDE.md`
- `agents/qa/AGENTS.md`
- `agents/qa/SOUL.md`
- `agents/qa/CLAUDE.md`

### Core and domain skills

- `.codex/skills/`

### Reusable templates

- `ops/templates/ticket-template.md`
- `ops/templates/engineer-handoff-template.md`
- `ops/templates/qa-report-template.md`
- `ops/templates/pm-work-cycle-template.md`

Reason:
- these assets already define portable behavior
- moving them now would create churn without increasing clarity enough

## Bucket 2: Keep In Place For Now As Generated Project State

These assets are evidence of workflow execution and should remain generated/project state, not reusable core.

- `ops/tickets/`
- `ops/handoffs/`
- `ops/qa/`

Reason:
- they are run history, not source assets
- they are useful for examples and QA evidence
- they must never be copied into presets as history

## Bucket 3: Normalize Before Any Move

These assets should stay where they are for now, but they need clearer ownership language before further extraction.

### Bootstrap and preset layer

- `presets/website.toml`
- `scripts/rensei-init.sh`

### Runtime-specific generation helper

- `scripts/gen-claude-agents.sh`

Reason:
- these already look like adapter/bootstrap assets
- but the repo does not yet have a dedicated `core/`, `adapters/`, or `bootstrap/` boundary on disk
- moving them now would be premature without an agreed physical layout

## Bucket 4: Move Later Into Clearer Reusable-Core Boundaries

These are the best future extraction candidates once the physical layout is ready.

### Candidate future layout

- `core/runtime/`
  - `CODEX-TEAM.md`
  - `ARCHITECTURE.md`
- `core/roles/`
  - `agents/...` role contracts and souls
- `core/skills/`
  - current `.codex/skills/`
- `core/templates/`
  - current `ops/templates/`

Reason:
- this would make the reusable foundation explicit
- but implementing that move should be a dedicated migration ticket, not part of the planning phase

## Bucket 5: Defer To Future Adapter Phase

These do not exist yet and should be created only after the core boundary is stabilized.

- `adapters/paperclip/`
- Paperclip-specific bootstrap wrapper
- Paperclip packaging/metadata generator
- Paperclip orchestration bridge
- any runtime-specific approval/budget/state integration

Reason:
- these depend on the adapter boundary being stable first
- they should not influence the shape of the reusable core prematurely

## Recommended Migration Order

### Step 1: Stabilize naming and ownership

Do now:
- keep current paths
- use `ARCHITECTURE.md` and this plan as the ownership model
- avoid structural churn

Do not do:
- move files into a new directory tree yet

### Step 2: Separate bootstrap concerns from core concerns logically

Next implementation tickets should:
- clarify that `presets/` and bootstrap scripts select from the core
- keep `ops/` history out of bootstrap/preset assets
- add more presets without redefining the core

Do not do:
- mix bootstrap refinement with Paperclip support

### Step 3: Create an explicit physical core boundary

Future implementation ticket:
- introduce a `core/` layout or equivalent
- move files in one controlled refactor
- keep compatibility shims where needed

Do not do:
- move runtime adapters in the same refactor

### Step 4: Add adapter layout and contracts

After core extraction:
- create an adapter directory and contract shape
- treat the current bootstrap CLI as the first adapter-like path

Do not do:
- implement Paperclip before adapter boundaries and inputs are explicit

### Step 5: Specify and implement the Paperclip adapter

Only after steps 1 through 4:
- define Paperclip adapter responsibilities
- implement the adapter against the stable core

## File-Level Current Recommendation

### Stay where they are for now

- `CODEX-TEAM.md`
- `ARCHITECTURE.md`
- `PIVOT.md`
- `agents/**`
- `.codex/skills/**`
- `ops/templates/**`
- `presets/website.toml`
- `scripts/rensei-init.sh`
- `scripts/gen-claude-agents.sh`

### Never treat as reusable source assets

- `ops/tickets/**`
- `ops/handoffs/**`
- `ops/qa/**`

### Future move candidates

- `CODEX-TEAM.md` -> future `core/runtime/`
- `agents/**` -> future `core/roles/`
- `.codex/skills/**` -> future `core/skills/`
- `ops/templates/**` -> future `core/templates/`
- `presets/**` -> future `bootstrap/presets/` or `adapters/bootstrap/presets/`
- `scripts/rensei-init.sh` -> future `bootstrap/` or adapter-facing CLI layer
- `scripts/gen-claude-agents.sh` -> future runtime-packaging adapter area

## Non-Goals

This plan does not:
- implement the physical extraction
- add Paperclip files
- rewrite bootstrap behavior
- redefine the current PM -> Engineer -> QA workflow

## Migration Safety Rules

- one structural concern per implementation ticket
- keep the current website bootstrap working until replacement behavior is verified
- do not move history directories into reusable-core locations
- do not let Paperclip requirements redefine the core before the adapter phase

## Next Tickets This Plan Enables

1. physical core boundary proposal and move plan
2. bootstrap layer normalization
3. runtime packaging adapter boundary
4. Paperclip adapter spec and later implementation
