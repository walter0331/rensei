# Rensei

Rensei is a portable agent-team workspace.

Its current job is to define, package, and validate a small role-based team with a clear operating loop:

- PM
- Engineer
- QA

Rensei is intentionally `Codex-first`.
Paperclip support exists as an adapter layer, not as the source of truth.

This README is written for AI agents, Codex agents, and Paperclip agents that need to understand how this repository is organized and where to look first.

## What This Project Is

Rensei is currently:

- a reusable `PM -> Engineer -> QA` team runtime
- a role package authoring system
- a file-based workflow for tickets, handoffs, and QA reports
- a bootstrap system for new projects
- a Paperclip adapter that packages the core team for Paperclip-compatible execution

Rensei is not currently:

- a fully autonomous company control plane
- a Paperclip-native source of truth
- a general-purpose agent marketplace
- a replacement for the local repository workflow

## Core Idea

Keep the reusable team core independent from any single runtime.

That means:

- authored role contracts live in `agents/`
- Codex runtime rules live in local repo files
- generated Paperclip files live under `adapters/paperclip/generated/`
- generated files are outputs, not authorship

If you are changing this repo, preserve that boundary.

## Current Product

The current product is a working agent-team operating system with two runtime paths:

1. Codex-local, file-based execution
2. Paperclip adapter packaging and provisioning

The most stable workflow today is still the Codex-first file loop:

1. PM creates a ticket in `ops/tickets/`
2. Engineer implements and writes a handoff in `ops/handoffs/`
3. QA verifies and records the result in `ops/qa/`
4. PM closes or reroutes work

## Source Of Truth

Use these directories as the primary authored sources:

- `agents/`
  - role contracts, role identity, Claude shims, skill backlogs
- `.codex/skills/`
  - Codex-native skills and workflows
- `ops/templates/`
  - reusable ticket, handoff, QA, and PM templates
- `core/`
  - extracted reusable docs and runtime documentation
- `presets/`
  - bootstrap preset definitions

Treat these as generated or adapter-owned outputs:

- `adapters/paperclip/generated/`
  - generated Paperclip bundles, configs, manifests, plans, previews

Do not edit generated Paperclip output as if it were authored truth.

## Repo Map

- `agents/pm/`, `agents/platform-engineer/`, `agents/qa/`
  - authored role packages
- `core/runtime/`
  - reusable runtime docs such as `CODEX-TEAM.md`
- `core/docs/`
  - architecture, migration, and adapter docs
- `.codex/skills/`
  - Codex-first skills
- `ops/tickets/`
  - PM-authored tickets
- `ops/handoffs/`
  - Engineer handoff artifacts
- `ops/qa/`
  - QA sign-off or rejection reports
- `ops/templates/`
  - reusable workflow templates
- `presets/`
  - bootstrap preset manifests
- `scripts/`
  - bootstrap entrypoints
- `adapters/paperclip/`
  - Paperclip-specific adapter logic
- `research/`
  - longer-form research and architecture memos

## Role Package Shape

Each role package is intentionally split into stable layers:

- `AGENTS.md`
  - operating contract
- `SOUL.md`
  - identity, posture, escalation style
- `CLAUDE.md`
  - optional Claude shim
- `skills-to-create.md`
  - workflows that should become skills instead of permanent prompt text

Detailed procedures should become skills, not permanent role file bloat.

## Codex Runtime

The Codex runtime is documented in [CODEX-TEAM.md](/Users/walterwork/work/rensei/CODEX-TEAM.md).

Use it when:

- running the team inside a shared repository
- validating process changes locally
- building new skills or templates
- iterating on role boundaries

The Codex runtime is intentionally file-based and lightweight.
It does not try to recreate a full company platform inside this repo.

## Paperclip Adapter

The Paperclip adapter is documented in [PAPERCLIP-ADAPTER.md](/Users/walterwork/work/rensei/PAPERCLIP-ADAPTER.md) and [adapters/paperclip/README.md](/Users/walterwork/work/rensei/adapters/paperclip/README.md).

Paperclip support is implemented in the repo and offline-validated for:

- generated `codex_local` agent bundles
- org seed generation
- provisioning plan generation
- guarded apply flow
- workflow bridge generation from `ops/` artifacts
- adapter validation

Important boundary:

- Paperclip is an adapter layer
- Paperclip is not the authoring source for roles or skills

## Bootstrap New Projects

Use the bootstrap script:

```bash
bash scripts/rensei-init.sh init <preset> <target>
```

Example:

```bash
bash scripts/rensei-init.sh init website /tmp/my-site
```

Preset definitions live in `presets/`.

## Generate A Paperclip Package

Generate the full offline Paperclip output:

```bash
bash adapters/paperclip/provision-offline.sh /Users/walterwork/work/rensei
```

Validate generated adapter assets:

```bash
bash adapters/paperclip/validate.sh
```

Apply the provisioning plan to a local Paperclip instance:

```bash
bash adapters/paperclip/apply-provisioning-plan.sh \
  --base-url http://localhost:3100 \
  --company-id <company-id> \
  --apply
```

For non-local targets, `--api-token` is required.

## Sync Into Existing Org

Import missing project agents into an existing Paperclip org and automatically attach Engineer + QA to the existing PM:

```bash
./renzai sync paperclip \
  --org <org-id> \
  --config adapters/paperclip/examples/agents.yaml \
  --base-url http://127.0.0.1:3100
```

The sync flow:

- reuses the existing PM agent (does not create default roles like CTO)
- creates missing Engineer/QA agents only
- fixes `reportsTo` for Engineer/QA to point at PM when needed
- writes an execution report to `adapters/paperclip/generated/codex-local/provisioning/sync-existing-org.last-run.json`

## Paperclip Validation Notes

Paperclip validation has two layers:

1. Offline validation inside this repo
2. Live validation against a running Paperclip instance

In practice, live validation should verify:

- generated role bundles exist per agent
- each agent points to its own bundle root
- managed bundle fields are present:
  - `instructionsRootPath`
  - `instructionsFilePath`
  - `instructionsEntryFile`
  - `instructionsBundleMode`
- internal Rensei roles are translated to Paperclip role enums when needed

When validating live Paperclip behavior, prefer API inspection over UI assumptions.

## Current Constraints

Current known realities:

- Codex-local runtime is the most mature path
- Paperclip support is real, but still under active validation
- generated Paperclip agents may need recreation when adapter config shape changes
- local live Paperclip testing can depend on environment access outside this sandbox

This means offline generation and validation should remain first-class.

## Rules For Other Agents

If you are another AI agent working in this repo:

- preserve the portable core vs adapter boundary
- do not move authored truth into generated outputs
- do not bloat role files with procedural content
- put repeatable workflows into skills
- use `ops/tickets/`, `ops/handoffs/`, and `ops/qa/` as the workflow record
- prefer validation by generated artifacts first, live runtime verification second
- when changing Paperclip support, verify role translation and bundle isolation explicitly

## Good First Files To Read

Start here:

1. [README.md](/Users/walterwork/work/rensei/README.md)
2. [CODEX-TEAM.md](/Users/walterwork/work/rensei/CODEX-TEAM.md)
3. [ARCHITECTURE.md](/Users/walterwork/work/rensei/ARCHITECTURE.md)
4. [PAPERCLIP-ADAPTER.md](/Users/walterwork/work/rensei/PAPERCLIP-ADAPTER.md)
5. [adapters/paperclip/README.md](/Users/walterwork/work/rensei/adapters/paperclip/README.md)

Then inspect the relevant role or adapter files for the task you are doing.
