# T-006 Engineer Handoff

## Implementation Summary
- Added a runnable repo-local bootstrap entrypoint at `scripts/rensei-init.sh`
- Implemented `init website <target>` using `presets/website.toml` as the source of truth
- Verified the command against a local temporary target and kept the result limited to runtime files, role files, templates, starter skills, and empty `ops/` history directories

## Interface Contract

### Inputs
- Required:
  - `scripts/rensei-init.sh init website <target>`
  - `presets/website.toml`
- Optional:
  - an empty or newly created target directory
- Constraints:
  - the first version is repo-local
  - only the `website` preset is supported
  - the script copies only curated starter assets and creates empty `ops/` history directories

### Outputs
- Required artifacts created in the target:
  - `CODEX-TEAM.md`
  - `agents/`
  - `.codex/skills/`
  - `ops/tickets/`
  - `ops/handoffs/`
  - `ops/qa/`
  - `ops/templates/`
- Required output properties:
  - runtime and preset files are copied deterministically from the source repo
  - `ops/tickets/`, `ops/handoffs/`, and `ops/qa/` exist but contain no copied history
  - the target receives only the curated starter skill set from the website preset

### Failure Behavior
- If the preset file is missing, the script exits with an error.
- If an included source file is missing, the script exits with an error.
- If an unsupported command or preset is requested, the script exits with an error.

## Files Changed
- `/scripts/rensei-init.sh`

## Test Surface
- Acceptance criterion 1:
  - Verify `scripts/rensei-init.sh` exists and documents `init website <target>`.
- Acceptance criterion 2:
  - Run `./scripts/rensei-init.sh init website <target>` against an empty target directory.
  - Verify the target contains:
    - `CODEX-TEAM.md`
    - `agents/`
    - `.codex/skills/`
    - `ops/tickets/`
    - `ops/handoffs/`
    - `ops/qa/`
    - `ops/templates/`
- Acceptance criterion 3:
  - Verify the target includes the reusable templates and only the curated starter skill set from `presets/website.toml`.
- Acceptance criterion 4:
  - Verify the target does not include copied `ops/tickets/`, `ops/handoffs/`, or `ops/qa/` history from this repo.
  - Verify no Paperclip-specific runtime assets were copied.
- Acceptance criterion 5:
  - Verify the invocation path is documented by the script usage and this handoff.

Sample inputs / reproduction steps:
- From repo root, run:
  - `./scripts/rensei-init.sh init website /tmp/rensei-website-bootstrap`
- Inspect the generated file tree under the target.
- Compare the generated assets against `presets/website.toml`.

Expected outputs:
- The command completes successfully.
- The target contains the expected bootstrap structure.
- The target starts with empty `ops/` history and curated starter assets only.

Edge cases:
- Unsupported preset name.
- Missing source file listed in the preset.
- Target exists already but lacks the expected runtime structure before bootstrap.

Known limitations:
- This MVP does not publish or install a global CLI.
- This MVP does not rewrite role missions specifically for websites.
- This MVP supports only the `website` preset.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a local bootstrap script and file-copy workflow.

## Assumptions Log
- Assumed a Bash script is sufficient for the first deterministic local bootstrap.
- Assumed the target may already exist, so the script creates missing structure rather than requiring a pristine directory.
