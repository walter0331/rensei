# Paperclip Adapter Refactor Plan

## Purpose

This document turns the retrospective and research work into a concrete refactor sequence for the Paperclip adapter layer.

It does not start the refactor by itself.
It defines:
- what should change
- what should stay stable
- what order reduces risk

## Why Refactor

The current Paperclip adapter works end-to-end, but the implementation shape is less maintainable than the architecture intends.

The main refactor drivers are:
- role metadata is too fragmented
- serialization is too manual in parts of the pipeline
- pipeline orchestration is spread across multiple scripts
- shell is carrying more data-modeling responsibility than it should

## What Stays Stable

These decisions remain valid and should be preserved:
- portable core first
- Paperclip as adapter layer, not source of truth
- generated runtime-facing output
- PM -> Engineer -> QA workflow semantics
- preset-driven bootstrap model
- guarded live-apply behavior

## Refactor Goals

1. Make role metadata easier to extend.
2. Reduce manual JSON/string assembly risk.
3. Make the offline Paperclip pipeline easier to understand and run.
4. Introduce stronger validation at adapter boundaries.
5. Improve maintainability without forcing an all-at-once rewrite.

## PM Plan

### PM framing
PM should treat this as a controlled maintainability refactor, not a product pivot.

The refactor must:
- preserve the current working outputs
- preserve the portable-core boundary
- improve extension cost for future roles and runtimes
- avoid mixing architecture cleanup with unrelated feature work

### PM sequencing principles
1. Refactor the metadata boundary first.
2. Refactor serialization before adding new adapter features.
3. Add one obvious offline entrypoint before touching live apply behavior.
4. Keep bootstrap changes narrow and deliberate.
5. Defer any larger runtime/toolchain decision until the typed-path spike is complete.

## Engineer Plan

### Engineer target direction
The adapter layer should move toward:
- structured role metadata
- safer serialization
- clearer separation of:
  - data model
  - generation
  - orchestration
  - apply behavior

### Recommended technical direction
Near-term:
- keep the current outputs and file contracts stable
- reduce Bash responsibility in the most change-prone areas

Likely medium-term direction:
- typed implementation layer for `adapters/paperclip/`
- structured role metadata source
- schema-aware validation for generated artifacts

### Refactor constraints
- do not rewrite the portable core
- do not move authored role truth into Paperclip-only files
- do not break current generated output paths unless compatibility is preserved
- do not couple the refactor to a live Paperclip environment

## Proposed Ticket Sequence

### T-024 Typed Adapter Spike
Goal:
- evaluate the best typed implementation path for `adapters/paperclip/`

Deliverable:
- a technical spike comparing Python-first vs TypeScript-first for the adapter layer
- explicit recommendation on language, packaging, and validation approach

### T-025 Structured Role Metadata Proposal
Goal:
- replace fragmented role metadata logic with a more extensible source model

Deliverable:
- proposed structured metadata format
- migration compatibility plan from current shell metadata helpers

### T-026 Safe Serialization Refactor
Goal:
- eliminate remaining manual JSON assembly risk in the adapter layer

Deliverable:
- safer generation path for bundle/org/provisioning artifacts

### T-027 Offline Orchestrator Entry Point
Goal:
- provide one obvious offline command for the Paperclip generation pipeline

Deliverable:
- single orchestrator for:
  - bundle generation
  - org seed generation
  - provisioning plan generation
  - workflow sync plan generation

### T-028 Validation Boundary
Goal:
- add explicit validation for role metadata, generated manifests, and provisioning plans

Deliverable:
- schema or contract validation at adapter boundaries

### T-029 Bootstrap Parser Review
Goal:
- decide whether bootstrap preset parsing should remain shell-based or move to a safer helper

Deliverable:
- decision record and, if justified, a narrow parser improvement path

## Decision Gates

Before starting implementation tickets after `T-024`:
- confirm target runtime/language for adapter refactor
- confirm whether role metadata should be file-based, typed-module-based, or schema-first
- confirm compatibility expectations for existing generated outputs

Before any live-apply refactor:
- keep dry-run behavior as the default
- preserve explicit approval gating

## Risks

1. Over-refactoring too early
   - mitigation: keep outputs stable and refactor one boundary at a time

2. Rewriting the adapter while also changing core semantics
   - mitigation: keep core and adapter work explicitly separate

3. Choosing a new toolchain without enough evidence
   - mitigation: start with a typed-path spike and decision record first

4. Breaking current Paperclip support during cleanup
   - mitigation: require compatibility checks on generated outputs for each refactor step

## Definition Of Done

This plan is done when:
- PM and Engineer have a shared refactor sequence
- the sequence is scoped into implementation-ready tickets
- no immediate rewrite is implied without a decision gate
- the next ticket can begin from this document without redoing the debate
