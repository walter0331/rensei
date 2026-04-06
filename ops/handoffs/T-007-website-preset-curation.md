# T-007 Engineer Handoff

## Implementation Summary
- Added a single source-of-truth website preset artifact at `presets/website.toml`
- Listed the exact runtime, role files, templates, and starter skills to install by default
- Explicitly excluded prior `ops/` history and excluded non-essential advanced skills from the first website preset

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-007-website-preset-curation.md`
  - current role files under `agents/`
  - current templates under `ops/templates/`
  - current skills under `.codex/skills/`
- Optional:
  - `CODEX-TEAM.md`
  - `PIVOT.md`
- Constraints:
  - the preset must be deterministic
  - the preset must be lean enough for a fresh website repo
  - the preset must not include prior ticket, handoff, or QA history

### Outputs
- Required artifact created:
  - `presets/website.toml`
- Required output properties:
  - explicitly lists included role files, templates, and skills
  - explicitly lists excluded history paths
  - documents website-preset assumptions

### Failure Behavior
- If the preset omitted key included or excluded paths, QA should reject the ticket.
- If the preset required hidden copy logic not visible in the artifact, QA should reject the ticket.
- If the preset included prior `ops/` history or Paperclip-specific assumptions, QA should reject the ticket.

## Files Changed
- `/presets/website.toml`

## Test Surface
- Acceptance criterion 1:
  - Verify `presets/website.toml` exists.
- Acceptance criterion 2:
  - Verify the preset explicitly lists included role files, templates, and skills.
- Acceptance criterion 3:
  - Verify the preset excludes `ops/tickets/`, `ops/handoffs/`, and `ops/qa/` history.
  - Verify the preset excludes skills not needed for initial website bootstrap.
- Acceptance criterion 4:
  - Verify the preset documents website-specific assumptions.
- Acceptance criterion 5:
  - Verify the preset is inspectable as a single source of truth and can guide the future CLI without hidden decisions.

Sample inputs / reproduction steps:
- Open `presets/website.toml`.
- Compare listed includes against the current role, template, and skill inventory.
- Inspect excluded paths and excluded skills.
- Compare the preset's intended behavior to the bootstrap scope defined in `T-006`.

Expected outputs:
- One deterministic preset artifact exists.
- The file makes the website starter pack explicit enough for CLI implementation.
- The preset is lean and excludes repo-specific history.

Edge cases:
- A required file class is implied but not listed.
- A history directory is not explicitly excluded.
- The preset includes advanced skills that a fresh website repo would not need immediately.

Known limitations:
- This ticket defines the preset only; it does not implement the bootstrap CLI.
- This ticket does not yet provide website-specific rewritten role missions.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a single local preset manifest.

## Assumptions Log
- Assumed the first website preset should prioritize operational clarity over domain breadth.
- Assumed advanced context-engineering and prompt-testing skills can be layered in later instead of being installed by default.
