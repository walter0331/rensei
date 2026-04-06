# T-018 Engineer Handoff

## Implementation Summary
- Added a new bootstrap preset:
  - `presets/paperclip.toml`
- Updated the bootstrap CLI to support preset-driven initialization for any preset file in `presets/`, including `paperclip`.
- Kept `website` support intact while adding the new `paperclip` path.
- Verified the Paperclip preset installs:
  - core runtime docs
  - PM, platform-engineer, and QA role files
  - reusable ops templates
  - selected core skills
  - Paperclip adapter generator assets

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-018-paperclip-bootstrap-preset.md`
  - `BOOTSTRAP.md`
  - `presets/website.toml`
  - `scripts/rensei-init.sh`
  - `adapters/paperclip/`
- Required command input:
  - preset name
  - target directory
- Constraints:
  - bootstrap remains preset-driven
  - generated `adapters/paperclip/generated/` output is excluded from the starter pack
  - prior `ops/` history remains excluded

### Outputs
- Required artifacts created:
  - `presets/paperclip.toml`
- Required artifacts updated:
  - `scripts/rensei-init.sh`
- Required output properties:
  - CLI accepts `init paperclip <target>`
  - the target project receives the Paperclip adapter generators and shared metadata library
  - the target project does not receive generated bundle output
  - the target project starts with empty `ops/` history directories

### Failure Behavior
- If `init paperclip <target>` is unsupported, QA should reject the ticket.
- If the Paperclip preset copies generated adapter output, QA should reject the ticket.
- If the CLI regresses `website` preset behavior, QA should reject the ticket.
- If the preset hardcodes Paperclip logic outside normal preset selection, QA should reject the ticket.

## Files Changed
- `/presets/paperclip.toml`
- `/scripts/rensei-init.sh`

## Test Surface
- Acceptance criterion 1:
  - Verify the CLI usage and code support `init paperclip <target>` and still support `init website <target>`.
- Acceptance criterion 2:
  - Verify `presets/paperclip.toml` exists and defines the starter pack.
- Acceptance criterion 3:
  - Run:
    - `bash scripts/rensei-init.sh init paperclip tmp/rensei-paperclip-bootstrap`
  - Verify the target contains:
    - `CODEX-TEAM.md`
    - `PAPERCLIP-ADAPTER.md`
    - `RUNTIME-PACKAGING.md`
    - `agents/`
    - `ops/templates/`
    - `adapters/paperclip/README.md`
    - `adapters/paperclip/gen-codex-local-bundle.sh`
    - `adapters/paperclip/gen-org-seed.sh`
    - `adapters/paperclip/lib/role-metadata.sh`
- Acceptance criterion 4:
  - Verify the target does not contain:
    - `adapters/paperclip/generated/`
    - prior ticket, handoff, or QA history
- Acceptance criterion 5:
  - Verify the bootstrap command is inspectable and repeatable from CLI output and file inspection.

Sample inputs / reproduction steps:
- `bash scripts/rensei-init.sh init paperclip tmp/rensei-paperclip-bootstrap`
- `bash scripts/rensei-init.sh init website tmp/rensei-website-bootstrap`

Expected outputs:
- both presets bootstrap successfully
- Paperclip target contains generator inputs but not generated bundle artifacts

Edge cases:
- unsupported preset handling regresses
- Paperclip preset accidentally copies generated output
- website preset stops working

Known limitations:
- The Paperclip preset bootstraps adapter generation tooling, not live Paperclip company provisioning.

## Token Budget Note
- Not applicable for this ticket. The deliverable is bootstrap packaging logic.

## Assumptions Log
- Assumed a generic preset-file lookup is preferable to special-casing the `paperclip` preset in bootstrap code.
- Assumed the Paperclip starter pack should include the adapter generators but not checked-in generated adapter output.
