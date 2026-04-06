# T-018 Paperclip Bootstrap Preset

## Owner
PM

## Assignee
platform-engineer

## Goal
Make Paperclip support bootstrap-able into a new project by adding a preset-driven `paperclip` install path to the bootstrap CLI.

## Scope
- Included: add a Paperclip preset manifest
- Included: update the bootstrap CLI to support preset-driven initialization beyond `website`
- Included: install the Paperclip adapter generators and supporting docs into bootstrapped projects
- Excluded: copying generated Paperclip bundle outputs into starter projects
- Excluded: live Paperclip provisioning or orchestration

## Context Package
- `BOOTSTRAP.md`
- `presets/website.toml`
- `scripts/rensei-init.sh`
- `adapters/paperclip/`
- Constraint: keep bootstrap preset-driven and keep generated history/bundle output out of starter packs

## Acceptance Criteria
1. The bootstrap CLI supports `init paperclip <target>` without breaking `init website <target>`.
2. The repo contains a `presets/paperclip.toml` manifest that defines the Paperclip starter pack contents.
3. Running the Paperclip preset bootstrap installs the portable core role package, reusable templates, and Paperclip adapter generator assets into the target project.
4. The Paperclip preset does not copy generated `adapters/paperclip/generated/` output or prior ops history into the target project.
5. QA can verify the result by file inspection and one documented bootstrap command.

## Definition Of Done
- A Paperclip starter pack can be bootstrapped into a new project
- The CLI remains preset-driven
- The output contains generator inputs and adapter tooling, not stale generated bundle artifacts

## Status
closed

## Notes
- Assumptions: the first Paperclip bootstrap should install generation tooling rather than precomputed generated bundles.
- Escalations: if the preset requires runtime-specific project rewrites beyond file selection, stop and return to PM.
