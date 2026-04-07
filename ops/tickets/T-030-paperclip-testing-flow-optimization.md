# T-030 Paperclip Testing Flow Optimization

## Owner
PM

## Assignee
platform-engineer

## Goal
Design and implement a better Paperclip testing flow so Codex can verify the Paperclip integration directly as much as possible instead of depending on manual user-run validation steps.

## Scope
- Included: investigate why Codex cannot directly verify the local Paperclip server
- Included: document the current testing bottleneck between repo-local generation and live Paperclip validation
- Included: propose and then implement the best testing flow for this environment
- Excluded: changing the Paperclip product itself

## Issue
The current Paperclip adapter can generate correct local artifacts, but the highest-value verification step still depends on the user manually calling the local Paperclip server.

That breaks the ideal testing loop because:
- Codex can validate repo-local generation
- the user can validate live Paperclip behavior
- but the verification path is split across two execution contexts

This makes product validation slower, less repeatable, and more error-prone than it should be.

## Facts
1. Repo-local generation and validation work from Codex:
   - bundle generation
   - org seed generation
   - provisioning plan generation
   - dry-run apply preview
   - workflow sync plan generation

2. User-run local API calls to `http://localhost:3100` succeed and return live Paperclip state.

3. Equivalent API calls from Codex's execution context fail to connect to `localhost:3100`.

4. This means the testing gap is not just a missing script.
   It is also an environment-boundary problem between:
   - Codex sandbox execution
   - the user's locally running Paperclip process

## Questions To Answer
1. Why exactly can Codex not access the local Paperclip server from its execution context?
2. What is the cleanest testing flow that minimizes manual steps?
3. Should the solution be:
   - an environment bridge
   - a local test export/import flow
   - a user-run verification helper that Codex can consume deterministically
   - or a different testing architecture entirely

## Desired Outcome
The final testing flow should let Codex own as much of the validation loop as possible.

The ideal result is:
- Codex generates Paperclip artifacts
- Codex runs a deterministic verification path
- any remaining user step is minimal, explicit, and machine-consumable

## Acceptance Criteria
1. The repo contains a documented explanation of the current Paperclip testing access limitation.
2. The team defines the target testing flow for Paperclip integration validation.
3. The target flow minimizes manual user steps and makes any required user step explicit and reproducible.
4. The ticket sequence or implementation plan for that improved testing flow is documented.
5. QA can verify the result by file inspection and, if applicable, one repeatable local verification path.

## Definition Of Done
- The current testing bottleneck is documented clearly
- The access issue is framed as an environment/testing problem, not just a bug
- A better target testing flow is defined
- The next implementation steps are clear

## Status
ready-for-qa

## Notes
- Current evidence suggests the user's local Paperclip server is reachable from their shell but not from Codex's sandboxed execution context.
- The best solution may be a hybrid testing workflow rather than full direct localhost access from Codex.
