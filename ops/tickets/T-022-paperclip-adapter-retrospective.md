# T-022 Paperclip Adapter Retrospective

## Owner
PM

## Assignee
pm

## Goal
Capture the current Paperclip adapter maintainability issues, the factual observations from review, and what the team learned before making any immediate code changes.

## Scope
- Included: retrospective review of `code_review.md` and `code_review_advice.md`
- Included: document the issue, facts, lessons learned, and likely follow-up directions
- Excluded: immediate refactor work
- Excluded: changing the current Paperclip support implementation in this ticket

## Context Package
- `code_review.md`
- `code_review_advice.md`
- `adapters/paperclip/`
- `scripts/rensei-init.sh`
- `ops/tickets/T-016-paperclip-codex-local-bundle.md`
- `ops/tickets/T-017-paperclip-org-seed-manifest.md`
- `ops/tickets/T-018-paperclip-bootstrap-preset.md`
- `ops/tickets/T-019-paperclip-provisioning-payloads.md`
- `ops/tickets/T-020-paperclip-apply-command.md`
- `ops/tickets/T-021-paperclip-workflow-bridge.md`

## Issue
The Paperclip adapter layer works functionally, but the current implementation is harder to extend and maintain than the architecture intended.

The main concern is not whether the adapter works today. It does.
The concern is that adding roles, changing metadata, or evolving the pipeline will require edits across brittle implementation details rather than changes at a clean data boundary.

## Facts
1. The current adapter pipeline is real and end-to-end:
   - bundle generation
   - org seed generation
   - provisioning payload generation
   - guarded apply path
   - workflow bridge

2. The current role metadata is centralized in [adapters/paperclip/lib/role-metadata.sh](/Users/walterwork/work/rensei/adapters/paperclip/lib/role-metadata.sh), but each role attribute is split across separate bash functions.

3. The current org-seed and bundle generation rely on shell-based string assembly, including hand-built JSON in parts of the adapter layer.

4. The provisioning and apply scripts use Python logic embedded inside bash heredocs instead of standalone implementation files.

5. The Paperclip pipeline is understandable once read fully, but it still lacks one obvious offline orchestrator entrypoint for the whole generation chain.

6. The bootstrap preset approach is directionally good:
   - structured preset file
   - explicit includes/excludes
   - portable core preserved
   but the bootstrap parser itself is still a narrow bespoke awk parser.

7. The architectural intent documented in:
   - [ARCHITECTURE.md](/Users/walterwork/work/rensei/ARCHITECTURE.md)
   - [PAPERCLIP-ADAPTER.md](/Users/walterwork/work/rensei/PAPERCLIP-ADAPTER.md)
   - [RUNTIME-PACKAGING.md](/Users/walterwork/work/rensei/RUNTIME-PACKAGING.md)
   is stronger than some of the current low-level implementation choices.

## PM Review
From PM's perspective, the main issue is implementation drift from the extension goals.

The tickets correctly pushed the team toward:
- portable core first
- adapter layer second
- generated output instead of authored Paperclip source

But the review shows that extensibility was not carried all the way into the adapter metadata model.
The risk is process drag later:
- adding a new role costs too many edits
- reviewing adapter changes is harder than it should be
- follow-up tickets may become refactor tickets sooner than expected

PM conclusion:
- this is not a product failure
- this is a maintainability warning
- future implementation tickets should treat adapter ergonomics as first-class acceptance criteria

## Engineer Review
From Engineer's perspective, the review is fair.

The current implementation optimized for:
- zero-install local execution
- fast delivery
- no immediate dependency on a Node or TypeScript toolchain

Those were reasonable delivery constraints, but they were applied too broadly.
The result is that the adapter layer currently mixes:
- data modeling
- serialization
- orchestration
- CLI wrapping

inside shell scripts more than it should.

Engineer conclusion:
- the current implementation is acceptable as a working first slice
- it should not become the long-term shape of the adapter layer
- the next refactor should move toward structured role data and a typed implementation layer

## What We Learned
1. Good architecture docs are not enough by themselves.
   The implementation layer needs explicit maintainability constraints too.

2. The most-edited layer deserves the cleanest data model.
   For Paperclip support, that layer is role metadata and pipeline packaging.

3. "No extra runtime dependency" is a useful constraint for bootstrap, but not necessarily for the entire adapter implementation.

4. Generated adapter output was the right design choice.
   The weakness is in how the generated output is assembled, not in the generated-vs-authored boundary itself.

5. The next phase should prefer:
   - structured role definitions
   - safer serialization
   - clearer orchestration boundaries
   over adding more shell complexity.

## Recommended Follow-Up Directions
1. Separate retrospective from immediate action.
   No emergency rewrite is required.

2. Treat adapter maintainability as planned technical debt, not an invisible one.

3. When the team is ready to refactor, evaluate a typed implementation path for `adapters/paperclip/`.

4. Keep the portable core and preset model.
   The review does not invalidate those choices.

5. If refactor tickets are created later, they should likely start with:
   - structured role metadata
   - safer JSON generation
   - a clearer offline orchestration entrypoint

## MCP Skills, Tools, And Agents We Likely Need
The strongest happy paths are in decision quality and coordination quality, not in Paperclip-specific packaging.

### Skills that would improve architectural decisions
1. `architecture-decision-records`
   Why:
   - gives the team a disciplined place to record trade-offs
   - helps separate "working implementation" from "accepted long-term direction"
   - would have helped earlier when deciding whether bash was a delivery shortcut or a durable foundation

2. `multi-reviewer-patterns`
   Why:
   - architecture, maintainability, and delivery constraints are different review dimensions
   - one reviewer caught issues here, but a structured multi-review pass would scale better for future adapter changes

3. `team-communication-protocols`
   Why:
   - the repo already has a PM -> Engineer -> QA structure
   - this would tighten how architectural concerns are escalated before implementation hardens

4. `mcp-agent-orchestrator`
   Why:
   - useful for comparing planner-worker and evaluator-optimizer patterns against the current agent model
   - could help the team reason about whether some orchestration concerns belong in Paperclip, Codex runtime, or team process

### Tools or capabilities we would benefit from
1. ADR tooling or workflow support
   - not just documents, but a repeatable "research -> options -> choice -> consequence" path

2. Structured config validation
   - for role metadata, preset files, and adapter manifests
   - this is more important than new generation features right now

3. Safer serialization and schema-aware generation
   - especially for org seed and provisioning payloads
   - the review makes clear that correctness-by-construction is worth more than more shell output

### New agents that would improve the system
1. Architecture Reviewer
   Purpose:
   - reviews maintainability, extension cost, boundary integrity, and config-model quality before implementation hardens

2. Systems Librarian or Decision Recorder
   Purpose:
   - owns ADR hygiene, superseded decisions, and rationale traceability
   - keeps architecture knowledge from being buried in tickets and reviews

3. Runtime Integrator
   Purpose:
   - focuses specifically on adapter/runtime concerns like packaging, provisioning, and orchestration boundaries
   - reduces the risk that generic engineering delivery choices dominate runtime architecture decisions

## PM Research Note On Existing Happy Paths
PM reviewed MCP Market for reusable skills that match this need.

Most relevant existing skill directions:
- Architecture Decision Records
- Multi-Reviewer Patterns
- Team Communication Protocols
- MCP Agent Orchestrator

These are promising because they improve:
- decision documentation
- multi-angle review quality
- role coordination
- orchestration pattern selection

They do not replace:
- the Paperclip-specific adapter layer
- the repo's generated bundle outputs
- the current provisioning and workflow bridge implementation

So the practical conclusion is:
- borrow decision and review patterns from existing MCP skills
- keep Paperclip packaging/provisioning logic as repo-owned implementation
- consider adding an Architecture Reviewer capability before the next major adapter refactor

## Definition Of Done
- The retrospective captures the issue clearly
- The factual observations are separated from opinion
- PM and Engineer viewpoints are both represented
- The lessons learned are explicit
- No immediate code change is required by this ticket

## Status
closed

## Notes
- This ticket records a retrospective only.
- No implementation change is requested as part of this ticket.
- The typo in the original user prompt was normalized to the existing file `code_review_advice.md`.
