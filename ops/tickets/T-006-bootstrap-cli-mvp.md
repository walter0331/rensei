# T-006 Bootstrap CLI MVP

## Owner
PM

## Assignee
platform-engineer

## Goal
Create an MVP CLI entrypoint that bootstraps the Codex-first team system into a new target project with a `website` preset.

## Scope
- Included: add a runnable CLI entrypoint for `init website <target>` that installs the core runtime, templates, and curated skills into a target repo
- Included: make the first version copy files from this repo into the target project in a deterministic way
- Excluded: package publishing, global install flows, multi-domain presets beyond `website`, and external orchestration

## Context Package
- `CODEX-TEAM.md`
- `PIVOT.md`
- `ops/templates/ticket-template.md`
- `ops/templates/engineer-handoff-template.md`
- `ops/templates/qa-report-template.md`
- `ops/templates/pm-work-cycle-template.md`
- `.codex/skills/`
- `scripts/gen-claude-agents.sh`
- Constraint: optimize for one local MVP command, not a polished distribution story

## Acceptance Criteria
1. The repo contains a documented runnable CLI entrypoint for bootstrapping, such as `scripts/` or `bin/`, that supports `init website <target>`.
2. Running the CLI against an empty target directory creates the core runtime structure:
   - `CODEX-TEAM.md`
   - `agents/`
   - `.codex/skills/`
   - `ops/tickets/`
   - `ops/handoffs/`
   - `ops/qa/`
   - `ops/templates/`
3. The CLI installs the reusable templates and a curated starter skill set needed for the PM -> Engineer -> QA loop.
4. The CLI does not copy prior ticket history, handoff history, QA history, or Paperclip-specific assumptions into the new project.
5. QA can verify the bootstrap result by file inspection and one documented local invocation path.

## Definition Of Done
- The CLI entrypoint exists and can bootstrap a `website` project locally
- The handoff documents exact invocation, copied outputs, and known limitations
- The ticket is ready for QA once the CLI behavior and bootstrapped file tree can be inspected

## Status
closed

## Notes
- Assumptions: the first version can be repo-local and does not need packaging or installation outside the repo.
- Escalations: decide later whether the long-term product is a shell script, a real CLI package, or both.
- Engineer handoff created at `ops/handoffs/T-006-bootstrap-cli-mvp.md`.
- QA sign-off recorded at `ops/qa/T-006-bootstrap-cli-mvp.md`.
