# Pivot Analysis

## Intent

The original intent of this repo was to bootstrap a three-agent delivery chain inside a Paperclip-style org:

`PM -> Engineer -> QA`

That design is still visible and coherent in the current agent packages:
- PM decomposes goals, scopes context, routes work, and gates closure on QA
- Engineer implements against a bounded ticket and hands off a test surface
- QA verifies strictly against acceptance criteria and blocks closure on failure

The weak point is not the role design. The weak point is execution readiness.

The current repo contains:
- strong role boundaries
- clear handoff contracts
- a useful separation between `AGENTS.md`, `SOUL.md`, and `skills-to-create`

But it does not yet contain enough actual skills to make the team operational.

## What Paperclip Was Contributing

Paperclip appears to have been the intended control plane, not the core intelligence:
- org chart and reporting structure
- scheduled heartbeats / execution cycles
- task routing and status tracking
- budget and approval controls
- agent adapters for external runtimes

That means the repo's durable asset is not "Paperclip integration."
It is the operating model of the team.

## Why The Pivot Makes Sense

A Codex-first pivot is a good move at this phase because:
- Codex can operate directly in the workspace where the skills will be authored
- the missing capability is workflow execution, not org-chart theory
- skills are the real dependency for making the agents useful on any platform
- once the skills exist, Paperclip can be added back later as orchestration rather than treated as the foundation

In short:

Paperclip was meant to coordinate the team.
Codex can help build the team.

## New Recommended Interpretation

Treat the current repo as a portable agent-team spec with a Codex-first implementation path.

Near-term objective:
- make PM, Engineer, and QA usable as Codex agents in a shared workspace
- define and build the missing skills they need to actually collaborate

Later objective:
- reintroduce Paperclip only after the team's workflows are already proven locally

## Codex-First Team Shape

### PM
- owns decomposition
- owns scoped context packages
- owns handoff discipline
- owns completion gating
- in Codex, this role can act as the coordinator that decides when to delegate to Engineer or QA

### Engineer
- owns implementation
- owns interface contracts
- owns assumptions log
- owns QA handoff package

### QA
- owns verification
- owns adversarial testing
- owns sign-off vs rejection
- never repairs implementation directly

## Immediate Build Priority

The first milestone should not be "run the whole company."
It should be "make one Codex-native team cycle work end-to-end."

Recommended first skills to build:
- PM: `ticket-breakdown`
- PM: `context-package`
- PM: `qa-gate`
- Engineer: `interface-contract-design`
- Engineer: `test-surface-handoff`
- QA: `acceptance-criteria-test`
- QA: `rejection-report`

These are the minimum set needed to prove the loop.

## Migration Principle

Build in this order:

1. Codex-operable role contracts
2. Codex-native skills for the core loop
3. One end-to-end example workflow
4. Reusable templates for future skills
5. Optional Paperclip adapter/orchestration layer

## Practical Conclusion

The project is not really pivoting away from the original design.
It is preserving the original team design while changing the implementation order.

Old order:
- build Paperclip organization first
- then fill in skills

New order:
- build skills first in Codex
- then attach orchestration later if still useful

That is a healthier dependency order for this repo.
