# Code Review — Advice & Recommendations
**Author:** Claude (rensei-claude-agent worktree)
**Date:** 2026-04-07
**Companion to:** `code_review.md`

---

## Primary Recommendation: Rewrite the Adapter Layer in TypeScript

The current implementation uses bash for work that has outgrown bash. The three largest maintainability problems identified in `code_review.md` — case statement role metadata, hand-rolled JSON, and bespoke TOML parsing — are eliminated by default in TypeScript. This is not a style preference; it is a tool fit problem.

Paperclip, Codex CLI, and Claude Code are all TypeScript projects. Writing the adapter layer in the same language means:

- You can import Paperclip's API types directly instead of reverse-engineering their JSON schema from `echo` strings
- Codex's tool interfaces are typed and importable
- The provisioning code speaks the same language as the systems it provisions

---

## What to Rewrite and What to Keep

### Keep in bash

`scripts/rensei-init.sh` — the bootstrap CLI — is the one script that must run on a fresh machine with no setup. Bash has zero prerequisites. Keep this script, but simplify it: strip out the bespoke awk TOML parser and replace it with either:

- A hardcoded copy operation (if the preset concept is too early), or
- `node -e` / `npx tsx` for the TOML parsing step, with a Node version check and a clear error if Node is absent

### Rewrite in TypeScript

Everything under `adapters/paperclip/`:

| Current (bash) | Replacement (TypeScript) |
|---|---|
| `gen-codex-local-bundle.sh` | `src/adapters/paperclip/gen-bundle.ts` |
| `gen-org-seed.sh` | `src/adapters/paperclip/gen-org-seed.ts` |
| `gen-provisioning-payloads.sh` | `src/adapters/paperclip/gen-provisioning-payloads.ts` |
| `apply-provisioning-plan.sh` | `src/adapters/paperclip/apply-plan.ts` |
| `lib/role-metadata.sh` | `src/core/roles.ts` — typed config, no case statements |

---

## The Role Metadata Fix

Replace `lib/role-metadata.sh` (10 case statement functions) with one typed interface and one file per role.

**`src/core/types.ts`:**
```typescript
export interface RoleConfig {
  ref: string
  title: string
  displayName: string
  capabilities: string
  reasoning: "low" | "medium" | "high"
  search: boolean
  timeoutSec: number
  budgetMonthlyCents: number
  reportsToRef: string | null
  runtimeLoop: string
  icon: string
  permissions: {
    canHireDirect: boolean
    canSetSubordinateBudgets: boolean
    canAccessCompanySecrets: boolean
  }
}
```

**`src/roles/pm.ts`:**
```typescript
import type { RoleConfig } from "../core/types"

export const pm: RoleConfig = {
  ref: "pm",
  title: "Project Manager",
  displayName: "Rensai Project Manager",
  capabilities: "Break goals into tickets, coordinate engineer and QA flow, gate completion on QA sign-off",
  reasoning: "medium",
  search: true,
  timeoutSec: 900,
  budgetMonthlyCents: 2500,
  reportsToRef: null,
  runtimeLoop: "Review assigned goals, break them into tickets, route work to engineer and QA, and close work only after QA sign-off.",
  icon: "📋",
  permissions: {
    canHireDirect: false,
    canSetSubordinateBudgets: true,
    canAccessCompanySecrets: false,
  },
}
```

Adding a new role = add one file. The TypeScript compiler will error if any required field is missing. No case statements anywhere.

---

## The JSON Generation Fix

Replace the `gen-org-seed.sh` echo-string JSON construction with `JSON.stringify()`:

```typescript
import { writeFileSync } from "fs"
import { pm } from "../roles/pm"
import { platformEngineer } from "../roles/platform-engineer"
import { qa } from "../roles/qa"

const roles = [pm, platformEngineer, qa]

const seed = {
  generatedBy: "src/adapters/paperclip/gen-org-seed.ts",
  workspacePath,
  agents: roles.map(role => ({
    ref: role.ref,
    name: role.displayName,
    // ...rest of fields
  })),
}

writeFileSync(seedPath, JSON.stringify(seed, null, 2) + "\n")
```

Newlines in descriptions, quotes in capability strings, Unicode — all handled correctly by default.

---

## The Template System

For generating instructions files (the markdown output currently assembled by `cat` + heredoc), use a simple template approach. Template literals are sufficient for most cases:

```typescript
function renderInstructions(role: RoleConfig, agentsContent: string, soulContent: string): string {
  return [
    `# Generated Paperclip Instructions`,
    ``,
    `This file is generated. Edit source files in \`agents/${role.ref}/\` instead.`,
    ``,
    agentsContent,
    soulContent ? `\n---\n\n${soulContent}` : "",
  ].join("\n")
}
```

For more complex templates (if the Paperclip config structure grows), Handlebars or Mustache are good choices — both are well-maintained, zero-config, and available on npm.

---

## The Pipeline Entry Point Fix

Replace 4 separate scripts with one orchestrator:

```
scripts/
  rensei-init.sh          # bootstrap CLI — keep in bash
src/
  adapters/paperclip/
    gen-bundle.ts         # step 1: generate instructions + configs
    gen-org-seed.ts       # step 2: assemble org manifest
    gen-provisioning.ts   # step 3: build API request plan
    apply-plan.ts         # step 4: dry-run or live apply
    provision.ts          # orchestrator: runs steps 1–3 (step 4 is always manual)
```

`provision.ts` runs the full offline pipeline in one command. `apply-plan.ts` is always a separate explicit invocation — that boundary should be visible in the file structure.

---

## Toolchain

Minimal additions — no framework, no build complexity:

```json
{
  "devDependencies": {
    "typescript": "^5",
    "tsx": "^4",
    "@iarna/toml": "^3",
    "zod": "^3"
  }
}
```

- `tsx` — run TypeScript files directly, no compile step for development
- `@iarna/toml` — full-spec TOML parser, replaces the awk parser
- `zod` — schema validation for role config files and preset files, replaces silent parse failures with clear errors

For distribution as a CLI, `bun build --compile` produces a single self-contained binary with no runtime dependency — solving the bootstrap constraint without staying in bash.

---

## Migration Path

The existing bash scripts work today. Rewriting everything at once is not the goal. A staged approach:

1. **Add `src/core/types.ts` and `src/roles/`** — define typed role configs. No scripts change yet. This is purely additive.

2. **Rewrite `gen-codex-local-bundle` in TypeScript** — this is the highest-value target: it generates JSON and is the most likely to silently corrupt on malformed input.

3. **Rewrite `gen-org-seed` and `gen-provisioning-payloads`** — delete the Python heredocs, replace with standalone `.ts` files.

4. **Add the orchestrator `provision.ts`** — wire the pipeline into one command.

5. **Rewrite `apply-provisioning-plan`** — lowest priority, runs least often, already uses Python correctly.

6. **Simplify `rensei-init.sh`** — replace the awk TOML parser with `npx tsx` or remove the preset abstraction until it's needed.

Each step is independently shippable. The bash scripts and TypeScript scripts can coexist during migration — they read the same source files in `agents/`.

---

## Summary

| Decision | Recommendation |
|---|---|
| Language for adapter layer | TypeScript |
| Role metadata | One typed config file per role |
| JSON generation | `JSON.stringify()` |
| Python in bash heredocs | Standalone `.ts` files |
| Template system | Template literals first, Handlebars if complexity grows |
| Pipeline entry | Single `provision.ts` orchestrator |
| TOML parsing | `@iarna/toml` |
| Bootstrap CLI | Keep in bash, simplify TOML parsing step |
| Binary distribution | `bun build --compile` if zero-dependency install is required |

The preset system and the core/adapter separation are sound design decisions — they just need to be implemented in a language that supports the data modeling they require.
