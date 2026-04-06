# Paperclip Adapter Specification

## Purpose

This document defines how Paperclip support should attach to the portable core as a runtime adapter.

It does not redefine the core.
It does not replace the Codex-first base.
It exists to let the reusable core operate inside Paperclip's control-plane model later.

## Paperclip's Role In The System

Paperclip should be treated as a runtime adapter layer that provides:
- org and employee modeling
- runtime-specific agent packaging
- orchestration and scheduling hooks
- task routing integration
- budget and approval integration

Paperclip should not be treated as:
- the source of truth for core role identity
- the source of truth for reusable skills
- the owner of generic templates
- the new foundation of the system

## Adapter Boundary

Paperclip belongs at three adapter boundaries:

### 1. Runtime Packaging Adapter

Responsibilities:
- transform reusable role assets into Paperclip-compatible agent packages
- emit any runtime-specific metadata Paperclip needs
- preserve PM, Engineer, and QA identities without rewriting their core contracts

Inputs:
- reusable role files
- reusable skills
- reusable templates where needed

Outputs:
- Paperclip-facing packaged agent assets

### 2. Bootstrap Adapter

Responsibilities:
- install the reusable core into a Paperclip-oriented project layout when required
- apply Paperclip-specific packaging or config deltas without changing the reusable source assets

Inputs:
- reusable core assets
- preset selection
- Paperclip adapter defaults

Outputs:
- Paperclip-ready generated project output

### 3. Orchestration Adapter

Responsibilities:
- map the core ticket, handoff, and QA model into Paperclip's scheduling and routing model
- connect PM cycle flow to Paperclip execution triggers
- attach budget, approval, and status hooks

Inputs:
- ticket/handoff/QA artifact model
- core role semantics

Outputs:
- Paperclip runtime behavior that respects the core workflow

## What Must Remain Reusable Core

These must not be absorbed into the Paperclip layer:
- PM -> Engineer -> QA semantics
- role contracts
- role souls/identity
- reusable skills
- reusable templates
- architecture and migration rules
- preset intent

Paperclip may package or translate these assets.
It must not become their authoring source of truth.

## What Paperclip May Own

Paperclip-specific ownership is appropriate for:
- adapter config
- runtime metadata
- packaging logic
- orchestration bridge logic
- status/budget/approval integration
- translation between core artifacts and Paperclip runtime objects

## Runtime Assumptions The Adapter May Introduce

These assumptions are allowed only inside the adapter layer:
- scheduled execution cycles
- org-chart hierarchy
- runtime-specific employee or agent records
- budget enforcement hooks
- approval routing hooks
- adapter-specific status models

These assumptions must not leak back into:
- `CODEX-TEAM.md`
- reusable skills
- reusable templates

## Core To Paperclip Translation Points

### Role translation

Map:
- core PM role -> Paperclip manager/coordinator agent
- core Engineer role -> Paperclip implementation agent
- core QA role -> Paperclip verification agent

### Workflow translation

Map:
- core ticket creation -> Paperclip task or issue creation
- core handoff artifact -> Paperclip task output or attached context
- core QA report -> Paperclip verification or gate result

### Scheduling translation

Map:
- PM work cycle -> Paperclip scheduling or trigger model
- blocked/retry/escalation logic -> Paperclip workflow transitions

## Adapter Non-Goals

The Paperclip adapter should not:
- redesign the reusable core
- replace file-based local execution as the baseline
- require every project to use Paperclip
- absorb domain skills into Paperclip-only definitions

## Preconditions Before Implementation

Paperclip adapter implementation should wait until:
- reusable core boundaries are stabilized
- extraction order is agreed
- adapter directories and contracts are explicit
- the current bootstrap path remains working as a baseline

## Recommended Implementation Sequence

1. stabilize reusable core boundaries
2. normalize bootstrap vs adapter ownership
3. define runtime packaging adapter contract
4. implement Paperclip packaging adapter
5. implement Paperclip bootstrap/orchestration bridge

## Architecture Safety Test

A Paperclip-related change is valid when:
- it clearly lives in the adapter layer
- it does not move core authorship into Paperclip
- it can be removed without destroying the reusable core
- it preserves the sequence: extract common pieces first, add Paperclip second
