# T-008 Bootstrap Verification

## Owner
PM

## Assignee
qa

## Goal
Verify that the bootstrap CLI and website preset create a clean, usable starter project without leaking repo-specific history or assumptions.

## Scope
- Included: verify the CLI invocation, generated file tree, preset contents, and exclusions
- Included: verify that a bootstrapped website project contains the expected runtime assets and no copied ticket history
- Excluded: deeper website feature testing beyond bootstrap correctness

## Context Package
- `ops/tickets/T-006-bootstrap-cli-mvp.md`
- `ops/tickets/T-007-website-preset-curation.md`
- Future Engineer handoffs for `T-006` and `T-007`
- `CODEX-TEAM.md`
- Constraint: this is a bootstrap verification ticket, not a website product QA ticket

## Acceptance Criteria
1. QA can run or inspect one documented local bootstrap invocation for `init website <target>`.
2. The bootstrapped target contains the expected runtime files, directories, templates, and curated skills from the website preset.
3. The bootstrapped target does not contain copied `ops/tickets/`, `ops/handoffs/`, or `ops/qa/` history from this repo.
4. The bootstrapped target does not contain Paperclip-specific assumptions in the installed starter assets.
5. QA can write a sign-off or rejection based on inspection and the documented invocation path alone.

## Definition Of Done
- QA has a clear ticket ready for execution once Engineer finishes `T-006` and `T-007`
- The verification surface is bounded and does not require inventing new acceptance criteria

## Status
closed

## Notes
- Assumptions: this ticket should stay blocked until the bootstrap implementation and preset artifact exist.
- Escalations: if verification requires undocumented environment setup, reject and return to PM.
- QA sign-off recorded at `ops/qa/T-008-bootstrap-verification.md`.
