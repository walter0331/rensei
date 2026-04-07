# Paperclip Adapter

This directory contains runtime-specific adapter assets for Paperclip.

Authored role contracts remain in `agents/`.
Paperclip-facing files are generated outputs, not the source of truth.

## Adapter Shape

The current adapter uses:

- shell entrypoints for stable local commands
- structured role metadata under `adapters/paperclip/roles/`
- standalone Python modules under `adapters/paperclip/python/`

This keeps the existing command surface stable while moving data modeling and serialization into a safer implementation layer.

## Structured Role Metadata

Role metadata now lives in:

- `adapters/paperclip/roles/pm.json`
- `adapters/paperclip/roles/platform-engineer.json`
- `adapters/paperclip/roles/qa.json`

These files are the Paperclip adapter's structured metadata source for:

- role identity
- runtime defaults
- reporting relationships
- budget and permission defaults

## Codex Local Bundle

Generate a Paperclip-ready `codex_local` bundle for the current roles:

```bash
bash adapters/paperclip/gen-codex-local-bundle.sh /absolute/workspace/path
```

The command writes generated files to:

- `adapters/paperclip/generated/codex-local/instructions/<role>/AGENTS.md`
- `adapters/paperclip/generated/codex-local/instructions/<role>/SOUL.md`
- `adapters/paperclip/generated/codex-local/instructions/<role>/TOOLS.md`
- `adapters/paperclip/generated/codex-local/configs/`

Each generated config uses absolute paths for:

- `cwd`
- `instructionsFilePath`

And points at a managed instruction bundle root for each generated agent.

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
  --apply
```

For non-local targets, also provide:

```bash
--api-token pk_agent_or_board_token
```

Live apply writes:

- `adapters/paperclip/generated/codex-local/provisioning/last-apply.json`

The apply step:

- defaults to safe dry-run mode
- requires explicit approval intent via `--apply`
- allows unauthenticated local apply for `localhost` and `127.0.0.1` targets when the local Paperclip instance permits it
- requires `--api-token` for non-local targets
- uses `curl` for live API calls so local Paperclip verification works in sandboxed environments where Python socket access is restricted
- creates agents in dependency order
- resolves manager placeholders from earlier create responses

## Existing-Org Sync (One Command)

For an existing org that already has PM, run:

```bash
./renzai sync paperclip \
  --org <org-id> \
  --config adapters/paperclip/examples/agents.yaml \
  --base-url http://127.0.0.1:3100
```

Optional auth (required for non-local targets):

```bash
--api-token pk_agent_or_board_token
```

Expected config shape (`.yaml`, `.yml`, or `.json`):

```yaml
agents:
  pm:
    name: Rensai Project Manager
  platform-engineer:
    name: Rensai AI Platform Engineer
  qa:
    name: Rensai QA Agent
```

This flow:

- reuses PM when already present
- imports missing Engineer/QA agents only
- enforces Engineer/QA `reportsTo -> PM`
- avoids unrelated default-role creation
- writes `adapters/paperclip/generated/codex-local/provisioning/sync-existing-org.last-run.json`

Edge-case behavior:

- missing PM in org -> fail fast with explicit message
- duplicate matching names -> fail fast and require disambiguation
- invalid config shape/path -> fail fast before API writes

## Offline Orchestrator

Generate the full offline Paperclip adapter pipeline in one command:

```bash
bash adapters/paperclip/provision-offline.sh /absolute/workspace/path
```

This orchestrates:

- bundle generation
- org seed generation
- provisioning plan generation
- dry-run apply preview
- workflow sync plan generation
- validation

## Integrated Verification

Run offline verification first, then attempt live verification in one command:

```bash
bash adapters/paperclip/verify-integration.sh /absolute/workspace/path
```

This command:

- runs the full offline pipeline
- probes `GET <base-url>/api/health` (default: `http://127.0.0.1:3100`)
- writes a deterministic verification report:
  - `adapters/paperclip/generated/codex-local/verification/verify-integration.report.json`

To run live apply in the same flow:

```bash
bash adapters/paperclip/verify-integration.sh \
  /absolute/workspace/path \
  --base-url http://127.0.0.1:3100 \
  --company-id company_123 \
  --apply
```

For non-local targets, also provide:

```bash
--api-token pk_agent_or_board_token
```

If live access is unavailable from the current execution context, the report records:

- `overallStatus: partial-needs-user-step`
- an explicit `recommendedUserStep.runFromHostShell` command
- expected artifact paths that Codex can inspect afterward

## Validation

Validate role metadata and generated adapter outputs:

```bash
bash adapters/paperclip/validate.sh
```

This verifies:

- required structured role metadata fields
- generated bundle files
- org seed output
- provisioning outputs
- workflow bridge output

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
