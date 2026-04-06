# T-013 Engineer Handoff

## Implementation Summary
- Added `BOOTSTRAP.md` to define bootstrap-layer ownership and its relationship to the reusable core
- Kept the active website bootstrap path unchanged
- Tightened the CLI usage text so the current bootstrap path points back to the bootstrap-layer ownership doc

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-013-bootstrap-layer-normalization.md`
  - `presets/website.toml`
  - `scripts/rensei-init.sh`
  - `ARCHITECTURE.md`
  - `MIGRATION-PLAN.md`
- Optional:
  - existing bootstrap verification artifacts from `T-006` through `T-008`
- Constraints:
  - website bootstrap behavior must remain working
  - ownership clarity must improve without moving core assets
  - bootstrap must remain free of Paperclip-specific behavior

### Outputs
- Required artifacts created or updated:
  - `BOOTSTRAP.md`
  - `scripts/rensei-init.sh`
- Required output properties:
  - bootstrap ownership is explicit
  - current invocation path remains the same
  - preset-driven selection remains the source of installed asset choices

### Failure Behavior
- If bootstrap ownership remained implicit after the change, QA should reject the ticket.
- If the current website bootstrap path broke, QA should reject the ticket.
- If the change pulled Paperclip-specific behavior into bootstrap assets, QA should reject the ticket.

## Files Changed
- `/BOOTSTRAP.md`
- `/scripts/rensei-init.sh`

## Test Surface
- Acceptance criterion 1:
  - Verify the repo contains a bootstrap-layer ownership artifact.
- Acceptance criterion 2:
  - Verify the current `website` bootstrap path still works:
    - `bash scripts/rensei-init.sh init website <target>`
- Acceptance criterion 3:
  - Verify bootstrap assets do not copy or depend on `ops/` history as reusable input.
- Acceptance criterion 4:
  - Verify no Paperclip-specific behavior is introduced into the bootstrap layer.
- Acceptance criterion 5:
  - Verify the ownership model is understandable by file inspection and one documented local bootstrap path.

Sample inputs / reproduction steps:
- Open `BOOTSTRAP.md`.
- Run `bash scripts/rensei-init.sh init website <target>`.
- Compare the installed asset set to `presets/website.toml`.

Expected outputs:
- One explicit bootstrap ownership document exists.
- The current website bootstrap path remains valid.
- The bootstrap layer remains separate from generated project history and runtime-specific orchestration.

Edge cases:
- ownership is documented but the CLI path becomes stale
- bootstrap behavior implicitly depends on `ops/` history
- Paperclip adapter concepts leak into bootstrap responsibilities

Known limitations:
- This ticket normalizes ownership only; it does not move bootstrap files into future paths.
- The script remains repo-local and website-preset-only.

## Token Budget Note
- Not applicable for this ticket. The deliverable is documentation plus a small script-text update.

## Assumptions Log
- Assumed a dedicated bootstrap ownership document is the safest way to improve clarity before physical moves.
- Assumed behavior stability is more important here than directory normalization.
