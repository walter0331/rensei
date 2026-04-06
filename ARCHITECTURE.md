# Portable Core Architecture

## Purpose

This document defines the target architecture for turning the current Codex-first agent system into a portable core with runtime-specific adapters layered on top.

The goal is:
- extract common, reusable assets first
- keep the Codex workflow working during migration
- add Paperclip later as an adapter, not as a replacement foundation

## Design Principle

The system should be split into four layers:

1. reusable core
2. runtime adapters
3. presets and bootstrap assets
4. generated project output

Each layer should have a clear responsibility and a narrow reason to change.

## Layer 1: Reusable Core

The reusable core contains the assets that define how the agent team works regardless of runtime.

Core responsibilities:
- role boundaries
- handoff contracts
- QA gating model
- reusable skills
- reusable templates
- portable architecture and policy docs

Current assets that belong in the reusable core:
- `CODEX-TEAM.md`
- `agents/pm/AGENTS.md`
- `agents/pm/SOUL.md`
- `agents/qa/AGENTS.md`
- `agents/qa/SOUL.md`
- `agents/platform-engineer/AGENTS.md`
- `agents/platform-engineer/SOUL.md`
- `.codex/skills/`
- `ops/templates/`
- this architecture document

Core rules:
- must not depend on one runtime's scheduler or org model
- must remain usable in plain file-based local execution
- must expose stable extension points instead of hidden assumptions

## Layer 2: Runtime Adapters

Runtime adapters translate the reusable core into a specific execution environment.

Adapter responsibilities:
- runtime-specific bootstrap behavior
- runtime-specific packaging or layout
- runtime-specific invocation model
- runtime-specific metadata or orchestration hooks

Examples:
- Codex adapter
- Paperclip adapter
- future CLI packaging adapter

What belongs in an adapter:
- tool-specific wrappers
- environment-specific generated files
- runtime-specific metadata
- translation from the core model into a runtime's expectations

What does not belong in an adapter:
- role identity
- core PM -> Engineer -> QA workflow
- generic handoff contracts
- reusable QA logic

## Layer 3: Presets And Bootstrap Assets

Presets define which parts of the core should be installed for a particular starting context.

Bootstrap assets use those presets to materialize a project.

Responsibilities:
- choose a curated subset of core assets
- define domain assumptions
- create initial project structure

Current assets in this layer:
- `presets/website.toml`
- `scripts/rensei-init.sh`

Rules:
- presets choose from the core
- presets do not redefine the core
- bootstrap tooling reads preset artifacts rather than hard-coding project composition logic

## Layer 4: Generated Project Output

Generated project output is the result of bootstrapping into a target repo.

Responsibilities:
- hold copied runtime files
- hold local ticket state
- hold local handoffs and QA reports

Current examples:
- bootstrapped `CODEX-TEAM.md`
- bootstrapped `agents/`
- bootstrapped `.codex/skills/`
- bootstrapped `ops/`

Rules:
- generated projects should not be the source of truth for the reusable core
- generated ticket history must never be copied back into presets or core

## Current To Future Mapping

### Already core-like today

- `CODEX-TEAM.md`
- `agents/`
- `.codex/skills/`
- `ops/templates/`

### Already preset/bootstrap today

- `presets/website.toml`
- `scripts/rensei-init.sh`

### Already generated output today

- `ops/tickets/`
- `ops/handoffs/`
- `ops/qa/`

### Future adapter candidates

- Paperclip bootstrap/install wrapper
- Paperclip metadata generation
- runtime-specific agent packaging for Paperclip
- any scheduler or orchestration bridge

## Extension Points

The architecture should support new runtimes by adding adapters at these boundaries:

### 1. Bootstrap Adapter

Input:
- preset artifact
- reusable core assets

Output:
- generated project layout for the target runtime

### 2. Runtime Packaging Adapter

Input:
- role files
- skills
- templates

Output:
- runtime-specific agent packaging or metadata

### 3. Orchestration Adapter

Input:
- ticket, handoff, and QA artifact model

Output:
- runtime-specific routing, scheduling, or orchestration hooks

Paperclip belongs mainly in:
- runtime packaging adapter
- orchestration adapter

It should not own:
- the core role contracts
- the core skills
- the generic templates

## Customization Model

The system should be customizable in these ways:

- new presets can choose different subsets of core assets
- new runtimes can add adapters without rewriting the core
- domains can add new skills without changing role identity
- bootstrap tools can change packaging behavior without changing PM -> Engineer -> QA semantics

## Non-Goals

This architecture does not:
- implement Paperclip support
- require an immediate repo reorganization
- require replacing the current Codex-first runtime
- require every runtime to share identical file layouts

## Migration Constraints

- keep the current Codex bootstrap working while extraction happens
- do not mix reusable-core extraction with Paperclip implementation in one ticket
- avoid moving files until the target boundary is explicit and validated
- preserve the existing PM -> Engineer -> QA workflow during migration

## Practical Next Steps

1. Define the extraction plan for current assets into the architecture layers.
2. Keep the current Codex bootstrap as the first working adapter-like path.
3. Specify Paperclip as a runtime adapter after the reusable-core extraction plan exists.

## Architecture Test

A proposed change fits this architecture when:
- it is obvious which layer owns it
- it can be explained without runtime-specific leakage into the core
- it does not force Paperclip assumptions into reusable assets
- it reduces, rather than increases, duplication across runtimes
