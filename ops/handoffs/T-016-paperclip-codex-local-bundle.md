# T-016 Engineer Handoff

## Implementation Summary
- Added the first Paperclip adapter implementation at `adapters/paperclip/`.
- Added a documented generator:
  - `adapters/paperclip/gen-codex-local-bundle.sh`
- Added adapter usage notes:
  - `adapters/paperclip/README.md`
- Ran the generator against the current repo workspace and produced a Paperclip-ready `codex_local` bundle for:
  - `pm`
  - `platform-engineer`
  - `qa`
- Generated output now exists under:
  - `adapters/paperclip/generated/codex-local/instructions/`
  - `adapters/paperclip/generated/codex-local/configs/`

## Interface Contract

### Inputs
- Required:
  - `ops/tickets/T-016-paperclip-codex-local-bundle.md`
  - `PAPERCLIP-ADAPTER.md`
  - `RUNTIME-PACKAGING.md`
  - `agents/pm/AGENTS.md`
  - `agents/pm/SOUL.md`
  - `agents/platform-engineer/AGENTS.md`
  - `agents/platform-engineer/SOUL.md`
  - `agents/qa/AGENTS.md`
  - `agents/qa/SOUL.md`
- Required runtime reference:
  - official Paperclip Process Adapter docs for `codex_local`
- Required command input:
  - an absolute workspace path argument
- Constraints:
  - authored role/source assets remain in `agents/`
  - implementation is packaging output only
  - no live Paperclip orchestration, task sync, budgets API, or server dependency

### Outputs
- Required artifacts created:
  - `adapters/paperclip/README.md`
  - `adapters/paperclip/gen-codex-local-bundle.sh`
  - `adapters/paperclip/generated/codex-local/instructions/pm.md`
  - `adapters/paperclip/generated/codex-local/instructions/platform-engineer.md`
  - `adapters/paperclip/generated/codex-local/instructions/qa.md`
  - `adapters/paperclip/generated/codex-local/configs/pm.json`
  - `adapters/paperclip/generated/codex-local/configs/platform-engineer.json`
  - `adapters/paperclip/generated/codex-local/configs/qa.json`
- Required output properties:
  - each generated config uses `adapterType: "codex_local"`
  - each generated config includes absolute `cwd`
  - each generated config includes absolute `instructionsFilePath`
  - generated instructions files are built from authored role contracts plus role soul files
  - generated output is clearly marked as generated, not authored source

### Failure Behavior
- If the generator accepts a relative workspace path, QA should reject the ticket.
- If any role is missing either a generated instructions file or config JSON, QA should reject the ticket.
- If generated configs do not use Paperclip-style `codex_local` adapter fields, QA should reject the ticket.
- If the generator mutates authored role files instead of producing output separately, QA should reject the ticket.

## Files Changed
- `/adapters/paperclip/README.md`
- `/adapters/paperclip/gen-codex-local-bundle.sh`
- `/adapters/paperclip/generated/codex-local/instructions/pm.md`
- `/adapters/paperclip/generated/codex-local/instructions/platform-engineer.md`
- `/adapters/paperclip/generated/codex-local/instructions/qa.md`
- `/adapters/paperclip/generated/codex-local/configs/pm.json`
- `/adapters/paperclip/generated/codex-local/configs/platform-engineer.json`
- `/adapters/paperclip/generated/codex-local/configs/qa.json`

## Test Surface
- Acceptance criterion 1:
  - Verify the repo contains `adapters/paperclip/gen-codex-local-bundle.sh`.
- Acceptance criterion 2:
  - Run:
    - `bash adapters/paperclip/gen-codex-local-bundle.sh /Users/walterwork/work/rensei`
  - Verify the command produces instructions and config files for `pm`, `platform-engineer`, and `qa`.
- Acceptance criterion 3:
  - Inspect each generated config JSON and verify:
    - `adapterType` is `codex_local`
    - `adapterConfig.cwd` is absolute
    - `adapterConfig.instructionsFilePath` is absolute
    - `adapterConfig` contains Paperclip Codex-local fields including `command`, `model`, `modelReasoningEffort`, `search`, `promptTemplate`, `env`, `timeoutSec`, and `graceSec`
- Acceptance criterion 4:
  - Verify authored source remains in `agents/` and generated output lives under `adapters/paperclip/generated/`.
- Acceptance criterion 5:
  - Verify the local generation command is documented in `adapters/paperclip/README.md`.

Sample inputs / reproduction steps:
- `bash adapters/paperclip/gen-codex-local-bundle.sh /Users/walterwork/work/rensei`

Expected outputs:
- three generated instructions markdown files
- three generated Paperclip agent config JSON files
- all generated config paths are absolute and workspace-targeted

Edge cases:
- relative workspace path provided
- one role omitted from generation
- config generated but instructions path is relative
- generated output silently overwrites authored inputs

Known limitations:
- This ticket generates inspectable Paperclip bundle artifacts only; it does not create live Paperclip agent records.
- Secret references are placeholders intended for Paperclip secret storage, not local execution by themselves.
- The bundle assumes the current repo workspace as the target `cwd` used in generation.

## Token Budget Note
- Not applicable for this ticket. The deliverable is a packaging adapter and generated bundle output.

## Assumptions Log
- Assumed `codex_local` is the correct first adapter target because the current system is Codex-first and Paperclip documents a dedicated local Codex process adapter.
- Assumed generated output should stay in-repo and inspectable for QA instead of requiring a live Paperclip server.
- Assumed role-specific defaults for reasoning effort, search, and timeout are acceptable in the first adapter slice as long as they stay in generated adapter config rather than authored role source.
