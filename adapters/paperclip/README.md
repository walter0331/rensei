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

## Provisioning Payloads

Generate offline provisioning payloads from the org seed:

```bash
bash adapters/paperclip/gen-provisioning-payloads.sh
```

The command writes:

- `adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`

The provisioning plan:

- expands the current team into ordered Paperclip create-agent operations
- uses `POST /api/companies/{companyId}/agents` as the endpoint template
- keeps manager relationships as explicit `{{refs.<ref>.id}}` placeholders until live IDs exist
- stays safe for review before any real API call

## Apply Provisioning Plan

Preview or apply the provisioning plan:

```bash
bash adapters/paperclip/apply-provisioning-plan.sh
```

Dry-run preview writes:

- `adapters/paperclip/generated/codex-local/provisioning/apply-preview.json`

Live apply requires explicit flags:

```bash
bash adapters/paperclip/apply-provisioning-plan.sh \
  --base-url http://localhost:3100 \
  --company-id company_123 \
  --api-token pc_agent_or_board_token \
  --apply
```

Live apply writes:

- `adapters/paperclip/generated/codex-local/provisioning/last-apply.json`

The apply step:

- defaults to safe dry-run mode
- requires explicit approval intent via `--apply`
- creates agents in dependency order
- resolves manager placeholders from earlier create responses

## Workflow Bridge

Generate a Paperclip issue sync plan from the current `ops/` artifact flow:

```bash
bash adapters/paperclip/gen-issue-sync-plan.sh
```

The command writes:

- `adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json`

The workflow plan:

- creates Paperclip issues from ticket artifacts
- maps assignee roles to Paperclip agent placeholders
- appends engineer handoffs and QA reports as issue comments
- preserves the PM -> Engineer -> QA workflow semantics in Paperclip terms
