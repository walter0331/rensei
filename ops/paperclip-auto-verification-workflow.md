# Paperclip Auto-Verification Workflow

## Purpose

Provide one repeatable verification flow for Paperclip adapter outputs in this repo that lets Codex own as much of the loop as possible:

1. offline verification (required first)
2. live verification (required second, against a running Paperclip instance)

Generated artifacts under `adapters/paperclip/generated/` are validation outputs, not authored source-of-truth.

## Stage 0: Preconditions

- Run from repo root: `/Users/walterwork/work/rensei`
- Python 3 and shell entrypoints are available
- For live stage, Paperclip API endpoint is reachable

## Current Access Limitation (Environment Boundary)

The earlier bottleneck was not a generator bug. It was an execution-context boundary:

- the user's host shell could reach local Paperclip
- some Codex execution contexts could not reach that same host-local endpoint

This is environment-dependent. In this workspace on April 7, 2026, Codex can reach:

- `http://127.0.0.1:3100/api/health`
- `http://localhost:3100/api/health`

So the limitation should be treated as a runtime boundary risk, not a permanent adapter defect.

## Stage 1 + 2: Integrated Verification (Preferred)

### Command Entrypoint

```bash
bash adapters/paperclip/verify-integration.sh /Users/walterwork/work/rensei
```

This entrypoint runs:

- bundle generation
- org seed generation
- provisioning plan generation
- dry-run apply preview generation
- workflow bridge generation
- adapter validation
- live endpoint health probe

### Expected Success Signals

- Exit code `0`
- Output includes:
  - `Generated full offline Paperclip adapter pipeline.`
  - `Generated: .../adapters/paperclip/generated/codex-local/verification/verify-integration.report.json`
- Verification report contains:
  - `"overallStatus": "pass"`
- Generated artifacts exist:
  - `adapters/paperclip/generated/codex-local/configs/pm.json`
  - `adapters/paperclip/generated/codex-local/configs/platform-engineer.json`
  - `adapters/paperclip/generated/codex-local/configs/qa.json`
  - `adapters/paperclip/generated/codex-local/org/agents.seed.json`
  - `adapters/paperclip/generated/codex-local/provisioning/create-agents.plan.json`
  - `adapters/paperclip/generated/codex-local/provisioning/apply-preview.json`
  - `adapters/paperclip/generated/codex-local/workflow/issues.sync-plan.json`

### Deterministic Failure Signals

- Exit code `1`
- Output contains any `Missing generated` error
- Output contains usage error from orchestrator:
  - `Usage: python3 adapters/paperclip/python/orchestrate_offline.py /absolute/workspace/path`

### Deterministic Partial Signal (Needs Explicit User Step)

- Exit code `2`
- Verification report contains:
  - `"overallStatus": "partial-needs-user-step"`
  - `live.recommendedUserStep.runFromHostShell`

This means offline verification passed, but live verification could not complete from the current execution context.

## Optional Stage 3: Live Apply In Same Flow

Run integrated live apply:

```bash
bash adapters/paperclip/verify-integration.sh \
  /Users/walterwork/work/rensei \
  --base-url http://127.0.0.1:3100 \
  --company-id <company-id> \
  --apply
```

### Expected Success Signals

- Exit code `0`
- Verification report contains:
  - `"overallStatus": "pass"`
  - `"live": { "status": "pass", ... }`
- `adapters/paperclip/generated/codex-local/provisioning/last-apply.json` contains created entries.

### Deterministic Failure Signals

- Exit code `1`
- Apply guardrail errors:
  - `--base-url and --company-id are required in apply mode.`
  - `--api-token is required in apply mode for non-local Paperclip targets.`
- API apply errors:
  - `Apply failed for <ref>: HTTP <status>`
  - corresponding error entry in `last-apply.json`

## QA Deterministic Check Sequence

1. Run integrated verification command and confirm success or partial signal in the report.
2. If offline stage fails (`exit 1`), reject.
3. If report is partial (`exit 2`), run the explicit `recommendedUserStep.runFromHostShell` command.
4. If live apply was requested, inspect `last-apply.json` for created statuses and no error statuses.
5. Confirm no authored role changes were made under `adapters/paperclip/generated/`.

## Ticket Sequence For Continued Improvement

1. Keep integrated verification as the default command path.
2. If Codex live access fails in a given runtime, use report-driven user fallback as the deterministic bridge.
3. If this fallback happens repeatedly, open an infra ticket to align Codex execution networking with host-local services.
