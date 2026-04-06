# Bootstrap Layer

## Purpose

This document defines the current ownership of the bootstrap layer and how it relates to the reusable core.

The bootstrap layer is responsible for:
- selecting from reusable core assets
- materializing a starter project
- keeping project-history artifacts out of starter packs

It is not responsible for:
- defining role semantics
- defining reusable skills
- defining reusable templates

## Current Bootstrap Assets

The active bootstrap-layer assets are:
- `presets/website.toml`
- `scripts/rensei-init.sh`

## Ownership Rules

### Presets

Presets:
- choose which core assets are installed
- define starter-pack assumptions
- exclude generated project history

Presets do not:
- redefine the core contracts
- author new runtime semantics

### Bootstrap CLI

The bootstrap CLI:
- reads a preset
- copies curated core assets into a target
- creates empty generated-state directories

The bootstrap CLI does not:
- infer starter-pack contents without a preset
- treat `ops/` history as reusable source
- add runtime-specific orchestration behavior

## Current Compatibility Baseline

The current supported bootstrap path is:

```bash
bash scripts/rensei-init.sh init website <target>
```

This path must continue working while bootstrap ownership is being normalized.

## Relationship To Future Layout

Current assets:
- `presets/website.toml`
- `scripts/rensei-init.sh`

Planned future homes:
- `bootstrap/presets/website.toml`
- `bootstrap/cli/rensei-init.sh`

This ownership change should happen without changing the meaning of the bootstrap behavior.

## Safety Rules

- bootstrap selects from the core; it does not define the core
- generated project history is never bootstrap input
- Paperclip support belongs in a future adapter layer, not in the bootstrap layer yet
