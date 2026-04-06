# Paperclip Adapter

This directory contains runtime-specific adapter assets for Paperclip.

Authored role contracts remain in `agents/`.
Paperclip-facing files are generated outputs, not the source of truth.

## Codex Local Bundle

Generate a Paperclip-ready `codex_local` bundle for the current roles:

```bash
bash adapters/paperclip/gen-codex-local-bundle.sh /absolute/workspace/path
```

The command writes generated files to:

- `adapters/paperclip/generated/codex-local/instructions/`
- `adapters/paperclip/generated/codex-local/configs/`

Each generated config uses absolute paths for:

- `cwd`
- `instructionsFilePath`

This keeps the bundle inspectable without requiring a live Paperclip server.

## Org Seed Manifest

Generate an inspectable Paperclip team manifest for the current PM, platform-engineer, and QA package:

```bash
bash adapters/paperclip/gen-org-seed.sh /absolute/workspace/path
```

The command writes:

- `adapters/paperclip/generated/codex-local/org/agents.seed.json`

The seed manifest:

- records the current reporting tree
- references the generated `codex_local` config and instructions files
- includes budget, permissions, and runtime defaults
- keeps scheduling disabled until orchestration support is added
