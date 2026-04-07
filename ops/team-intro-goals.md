# Rensei Team Intro and Immediate Goals

## Team Purpose

Rensei delivers context-engineering tools that are easy to verify, easy to hand off, and safe to run across Codex-first and adapter runtimes.

## Role Boundaries

- PM
  - Owns ticket scope, acceptance criteria, and context packaging.
  - Routes work between Engineer and QA and closes the loop.
- Engineer
  - Implements only scoped ticket work.
  - Ships interface contracts, implementation output, and QA test surface.
- QA
  - Verifies acceptance criteria and interface contract behavior.
  - Produces sign-off or rejection evidence with reproducible findings.

## Collaboration Loop

1. PM creates a scoped ticket with acceptance criteria and context package.
2. Engineer implements and hands off contract + test surface.
3. QA verifies deterministically and reports pass/fail evidence.
4. PM closes, reroutes, or opens follow-up tickets.

## Immediate Goals (Current Iteration)

- Keep generated Paperclip artifacts verifiable without making them authored source-of-truth.
- Maintain strict separation between core role authorship (`agents/`) and adapter-generated output (`adapters/paperclip/generated/`).
- Standardize deterministic verification so QA can run the same checks offline first, then live.
- Reduce ambiguity in ticket handoff quality by requiring explicit contracts and expected failure behavior.

## Non-Goals (Current Iteration)

- Replacing PM/Engineer/QA with autonomous unreviewed execution.
- Treating `adapters/paperclip/generated/` as authored role content.
- Adding deployment or infrastructure automation in this workflow artifact.
