# Physical Core Boundary Proposal

## Purpose

This document proposes the future on-disk layout for the reusable core and its neighboring bootstrap and adapter layers.

It does not move files yet.
It exists to make the first extraction implementation ticket concrete and low-risk.

## Design Goal

The physical layout should make these truths obvious:
- reusable core assets are authored once
- bootstrap assets select from the core
- runtime adapters package or translate the core
- generated project output is never source of truth

## Proposed Future Layout

```text
core/
  runtime/
  roles/
  skills/
  templates/
  docs/

bootstrap/
  presets/
  cli/

adapters/
  packaging/
  paperclip/

examples/
  ops-history/
```

## Directory Responsibilities

### `core/runtime/`

Owns:
- runtime-agnostic operating docs

Planned contents:
- `CODEX-TEAM.md`

### `core/roles/`

Owns:
- PM, Engineer, and QA role contracts and identity assets

Planned contents:
- current `agents/pm/*`
- current `agents/platform-engineer/*`
- current `agents/qa/*`

### `core/skills/`

Owns:
- reusable Codex-first skills that define workflows, not runtime-specific packaging

Planned contents:
- current `.codex/skills/**`

### `core/templates/`

Owns:
- reusable ticket, handoff, QA, and PM-cycle templates

Planned contents:
- current `ops/templates/**`

### `core/docs/`

Owns:
- architecture and migration docs that govern the reusable core

Planned contents:
- `ARCHITECTURE.md`
- `MIGRATION-PLAN.md`
- `PAPERCLIP-ADAPTER.md`
- optionally `PIVOT.md` if kept as historical context

### `bootstrap/presets/`

Owns:
- curated starter-pack definitions for different project types

Planned contents:
- current `presets/website.toml`

### `bootstrap/cli/`

Owns:
- repo-local bootstrap entrypoints and helpers

Planned contents:
- current `scripts/rensei-init.sh`

### `adapters/packaging/`

Owns:
- runtime-packaging helpers that translate core assets into runtime-specific packaging

Planned contents:
- current `scripts/gen-claude-agents.sh` or its successor

### `adapters/paperclip/`

Owns:
- Paperclip-specific packaging, bootstrap, and orchestration adapter code

Planned contents:
- none yet

### `examples/ops-history/`

Owns:
- preserved example ticket/handoff/QA artifacts when we no longer want them mixed with reusable source areas

Planned contents:
- selected or archived contents from `ops/tickets/`, `ops/handoffs/`, and `ops/qa/`

## Current To Future Path Mapping

### Runtime docs

- `CODEX-TEAM.md` -> `core/runtime/CODEX-TEAM.md`

### Role assets

- `agents/pm/AGENTS.md` -> `core/roles/pm/AGENTS.md`
- `agents/pm/SOUL.md` -> `core/roles/pm/SOUL.md`
- `agents/pm/CLAUDE.md` -> `core/roles/pm/CLAUDE.md`
- `agents/platform-engineer/AGENTS.md` -> `core/roles/platform-engineer/AGENTS.md`
- `agents/platform-engineer/SOUL.md` -> `core/roles/platform-engineer/SOUL.md`
- `agents/platform-engineer/CLAUDE.md` -> `core/roles/platform-engineer/CLAUDE.md`
- `agents/qa/AGENTS.md` -> `core/roles/qa/AGENTS.md`
- `agents/qa/SOUL.md` -> `core/roles/qa/SOUL.md`
- `agents/qa/CLAUDE.md` -> `core/roles/qa/CLAUDE.md`

### Skills

- `.codex/skills/**` -> `core/skills/**`

### Templates

- `ops/templates/ticket-template.md` -> `core/templates/ticket-template.md`
- `ops/templates/engineer-handoff-template.md` -> `core/templates/engineer-handoff-template.md`
- `ops/templates/qa-report-template.md` -> `core/templates/qa-report-template.md`
- `ops/templates/pm-work-cycle-template.md` -> `core/templates/pm-work-cycle-template.md`

### Core docs

- `ARCHITECTURE.md` -> `core/docs/ARCHITECTURE.md`
- `MIGRATION-PLAN.md` -> `core/docs/MIGRATION-PLAN.md`
- `PAPERCLIP-ADAPTER.md` -> `core/docs/PAPERCLIP-ADAPTER.md`
- `PIVOT.md` -> `core/docs/PIVOT.md` or stay at repo root if retained as historical narrative

### Bootstrap assets

- `presets/website.toml` -> `bootstrap/presets/website.toml`
- `scripts/rensei-init.sh` -> `bootstrap/cli/rensei-init.sh`

### Packaging adapter assets

- `scripts/gen-claude-agents.sh` -> `adapters/packaging/gen-claude-agents.sh`

### Generated project state

- `ops/tickets/**` -> remain generated state, later optionally archived under `examples/ops-history/tickets/`
- `ops/handoffs/**` -> remain generated state, later optionally archived under `examples/ops-history/handoffs/`
- `ops/qa/**` -> remain generated state, later optionally archived under `examples/ops-history/qa/`

## Transition Constraints

### Constraint 1: Bootstrap compatibility first

The current `website` bootstrap must continue working while paths are being normalized.

This means:
- path moves require compatibility handling
- preset-driven copy logic must not break mid-transition

### Constraint 2: One ownership boundary per ticket

Do not move:
- core assets
- bootstrap assets
- packaging assets

all in the same implementation ticket.

### Constraint 3: Generated history stays out of reusable core

`ops/tickets/`, `ops/handoffs/`, and `ops/qa/` must not be moved into `core/`.

### Constraint 4: Paperclip stays out of the first move

No `adapters/paperclip/` implementation should be introduced before:
- core-path moves are stable
- bootstrap compatibility is preserved
- packaging adapter ownership is explicit

## Compatibility Strategy

During transition, the system should prefer:
- compatibility wrappers
- duplicate-read/single-write phases where needed
- documented source-of-truth declarations

The migration should avoid:
- big-bang moves
- hidden path changes inside bootstrap scripts
- mixing physical moves with Paperclip support

## Recommended Next Implementation Ticket After This Proposal

The next extraction implementation should focus on one of:

1. bootstrap-layer normalization with compatibility rules
2. packaging-adapter boundary extraction
3. first controlled `core/` move for one asset class

The safest first move is not a mass relocation.
It is a narrow change with explicit compatibility behavior.
