# Code Review — Rensei Codex Agent Team
**Reviewed by:** Claude (rensei-claude-agent worktree)
**Date:** 2026-04-07
**Scope:** `adapters/paperclip/`, `scripts/rensei-init.sh`, `adapters/paperclip/lib/role-metadata.sh`

---

## What the Codex Team Built

A Paperclip provisioning pipeline composed of:

1. `scripts/rensei-init.sh` — bootstrap CLI driven by TOML presets
2. `adapters/paperclip/gen-codex-local-bundle.sh` — generates instructions + JSON configs per role
3. `adapters/paperclip/gen-org-seed.sh` — assembles the agent org manifest
4. `adapters/paperclip/gen-provisioning-payloads.sh` — builds API request plan
5. `adapters/paperclip/apply-provisioning-plan.sh` — executes or dry-runs Paperclip API calls
6. `adapters/paperclip/lib/role-metadata.sh` — central metadata library for all roles

21 tickets closed, well-structured ops directory, clean ticket hygiene. The PM/QA workflow is solid.

---

## Your Instinct is Correct

The maintainability problem is real. Here's exactly where and why.

---

## Finding 1: Role Metadata as Case Statements

**File:** `adapters/paperclip/lib/role-metadata.sh`

This file is the core problem. Every attribute of every role — title, display name, capabilities, reasoning effort, search flag, timeout, budget, reports-to, runtime loop, icon, permissions — is encoded as a separate bash `case` statement. There are **10 separate functions**, each with the same 3-way case branch (`pm | platform-engineer | qa | *`).

What adding a 4th role looks like: edit `role-metadata.sh` in 10 places, in a file with no visual structure tying each role together. A human engineer cannot read one place and understand "here's what a PM role is." The data is shredded across functions.

Compare that to what it should look like — a file like `agents/pm/role.toml`:

```toml
title = "Project Manager"
display_name = "Rensai Project Manager"
capabilities = "Break goals into tickets..."
reasoning = "medium"
timeout_sec = 900
budget_cents = 2500
reports_to = null
```

Adding a role = add one file. The case statements disappear entirely.

---

## Finding 2: JSON Built by Hand with `echo`

**File:** `adapters/paperclip/gen-org-seed.sh` lines 70–103

The JSON org manifest is assembled with `echo "      \"key\": \"value\","` strings. The engineer wrote a `json_escape()` helper (a sed-based string replace), but it only handles `\` and `"`. It does not handle newlines, tabs, carriage returns, or Unicode control characters.

Any role description with a newline in it silently produces invalid JSON.

This is exactly the kind of thing that passes QA on static review (the values are currently clean) but breaks the first time someone writes a multi-paragraph mission statement in their AGENTS.md.

The fix is trivial — use Python's `json.dumps()` for serialization, which is already used in the provisioning scripts. The inconsistency is telling: the engineer used proper JSON serialization where they remembered to (Python scripts) and hand-rolled it where they didn't (bash heredoc generation).

---

## Finding 3: Python Embedded in Bash Heredocs

**Files:** `adapters/paperclip/gen-provisioning-payloads.sh`, `adapters/paperclip/apply-provisioning-plan.sh`

Both scripts embed ~50–90 lines of Python inside a `<<'PY'` heredoc in bash. The code is technically correct but:

- Editors don't syntax-highlight it as Python inside the heredoc
- The code cannot be imported, tested, or reused
- Stack traces reference lines by offset from the heredoc start, not the file
- The bash wrapping adds ceremony with no benefit

These should be standalone `.py` files called by the shell script. The bash layer should be argument parsing and delegation only.

---

## Finding 4: Implicit Pipeline with No Entry Point

The Paperclip adapter is a 4-step pipeline that must run in order. `gen-org-seed.sh` internally calls `gen-codex-local-bundle.sh` (line 26), but the caller has no way to know that from the outside. `gen-provisioning-payloads.sh` and `apply-provisioning-plan.sh` are completely separate invocations with no orchestrator tying them together.

There is no single `paperclip-provision.sh` that runs the full chain. Every new engineer learns the dependency order by running scripts in the wrong order and reading error messages.

---

## Finding 5: TOML Parser is Fragile Bespoke Awk

**File:** `scripts/rensei-init.sh` lines 24–63

The preset system uses a custom awk TOML parser. It handles the specific subset of TOML used in the current presets (section headers + string arrays). It will silently misparse:

- Inline comments in arrays (`"file.md", # comment`)
- Inline tables
- Multi-line strings
- Any TOML construct beyond what existed when the parser was written

The preset system itself is the right idea. The plumbing underneath it is fragile.

---

## Retrospective on Engineer Decision-Making

The engineer held one constraint throughout: **no external runtime dependencies** — pure bash + stdlib Python. This is a reasonable constraint for a bootstrap CLI. The failure was applying it to the wrong layer.

The constraint should govern CLI mechanics: "the bootstrap CLI must run without installing anything." That's correct. It should not govern the data model. A per-role TOML file doesn't add a runtime dependency — the awk parser already exists. The engineer made the harder choice (case statements) when the easier choice (structured data files) was already available in the same codebase.

The deeper pattern: **the engineer built a system that is closed to extension but open to breakage.** Closed: you can't add a role without touching implementation internals. Open to breakage: JSON built by string concatenation, TOML parsed by ad-hoc awk, implicit pipeline order.

Ticket T-009 ("Portable Core Architecture") explicitly called for "extension points so new runtimes can be added without rewriting the core." The architecture document was produced, but the implementation that followed (T-016 through T-021) didn't apply that principle to the metadata layer — which is the most-edited layer in practice.

---

## Summary: What Should Change

| Problem | Current | Better |
|---|---|---|
| Role metadata | 10 bash case statements in one file | One `role.toml` per role, parsed at build time |
| JSON generation | `echo "\"key\": \"value\""` in bash | Python `json.dumps()` already in the codebase |
| Python in shell | Heredoc-embedded, untestable | Standalone `.py` files called from bash |
| Pipeline entry | 4 separate scripts, implicit order | One orchestrator script |
| TOML parsing | Bespoke awk, incomplete subset | Document current limits explicitly |

The template system instinct is correct: structured data files (one per role) eliminate the case statement problem entirely and make the system self-documenting. The preset system in `rensei-init.sh` already demonstrates this thinking — apply the same principle one layer deeper to role identity.
