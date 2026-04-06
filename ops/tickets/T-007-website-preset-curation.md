# T-007 Website Preset Curation

## Owner
PM

## Assignee
platform-engineer

## Goal
Define the exact file set and role/skill subset that the `website` bootstrap preset should install.

## Scope
- Included: create a deterministic website preset manifest or equivalent source-of-truth artifact for bootstrap selection
- Included: choose which roles, templates, and skills belong in the default website starter pack
- Excluded: implementing non-website presets, dynamic preset discovery, or remote registries

## Context Package
- `CODEX-TEAM.md`
- `PIVOT.md`
- `agents/pm/AGENTS.md`
- `agents/platform-engineer/AGENTS.md`
- `agents/qa/AGENTS.md`
- `.codex/skills/`
- `ops/templates/`
- Constraint: keep the first preset lean enough for a new website repo to understand and use immediately

## Acceptance Criteria
1. The repo contains a single source-of-truth artifact that defines the `website` preset contents.
2. The preset explicitly lists which role files, templates, and skills are included by default.
3. The preset excludes prior `ops/` ticket history and excludes skills that are not needed for initial website project bootstrap.
4. The preset documents any domain-specific assumptions applied to a website project.
5. QA can verify the preset entirely by file inspection and by comparing it to the CLI bootstrap behavior.

## Definition Of Done
- A clear preset artifact exists for `website`
- The preset is narrow enough to support `T-006` without ad hoc file selection logic
- The ticket is ready for QA once the included/excluded file set is explicit

## Status
closed

## Notes
- Assumptions: the website preset should favor the core team loop plus the minimum domain skills needed to start website work.
- Escalations: if the preset needs rewritten role missions, capture that explicitly instead of hiding it in copy logic.
- Engineer handoff created at `ops/handoffs/T-007-website-preset-curation.md`.
- QA sign-off recorded at `ops/qa/T-007-website-preset-curation.md`.
