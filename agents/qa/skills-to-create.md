# Skills to Create

These workflows are too procedural for AGENTS.md or SOUL.md.
Each should become its own SKILL.md in a portable skills directory usable from Codex first.

---

## 1. `acceptance-criteria-test`

**Trigger:** QA receives a ticket from PM with acceptance criteria and engineer handoff.

**What it does:**
- Map each acceptance criterion to a testable assertion
- Execute or simulate each assertion
- Record pass/fail per criterion with evidence
- Flag any criterion that is ambiguous or untestable before proceeding

**Why a skill:** structured per-ticket workflow. The mapping step varies by tool type.

---

## 2. `interface-contract-verify`

**Trigger:** Engineer delivers an interface contract alongside the implementation.

**What it does:**
- Test input schema: valid inputs, invalid types, missing required fields, extra fields
- Test output schema: verify shape, types, and required fields on actual output
- Test failure behavior: trigger each documented failure mode and verify the response
- Compare actual behavior to documented contract — flag any divergence

**Why a skill:** critical for context engineering tools. Detailed enough to need its own checklist.

---

## 3. `adversarial-context-test`

**Trigger:** Testing any context compression, routing, or caching system.

**What it does:**
- Oversized input: input that exceeds the expected context window
- Malformed input: missing fields, wrong types, corrupted structure
- Empty input: zero-length or null context
- Boundary values: exactly at size/token limits
- Compression fidelity check: verify that compressed output preserves critical information
- Silent failure check: verify the system fails loudly rather than returning plausible-but-wrong output

**Why a skill:** adversarial testing SOP specific to context engineering systems. Not applicable to all tickets.

---

## 4. `prompt-tool-verify`

**Trigger:** Testing a prompt-driven generation tool.

**What it does:**
- Happy path: clean, well-formed input → verify output matches schema
- Schema boundary: minimum valid input, maximum valid input
- Adversarial prompt: contradictory instructions, schema-violating content
- Truncation test: trigger max-token cutoff and verify graceful failure
- Refusal test: verify the tool handles model refusals without silent failure
- Hallucination check: verify output does not contain content not derivable from input

**Why a skill:** generation tool testing has a distinct pattern from standard interface testing.

---

## 5. `token-budget-audit`

**Trigger:** Engineer has logged a token budget estimate in the ticket.

**What it does:**
- Run the happy path and measure actual token cost
- Run the worst-case input path and measure actual token cost
- Compare actual vs. claimed budget
- Flag any path that exceeds the claimed ceiling
- Document the variance with the actual measurement

**Why a skill:** quantitative verification step. Requires execution, not just inspection.

---

## 6. `rejection-report`

**Trigger:** One or more acceptance criteria, contract elements, or edge cases have failed.

**What it does:**
- Record what was tested
- For each failure: exact input used, actual output, expected output, severity (blocker / major / minor)
- State what the engineer must address
- State what does not need to change (to avoid unnecessary rework)
- Route to PM with the report attached

**Why a skill:** structured output format that must be consistent across all rejections for PM to act on them reliably.

---

## 7. `regression-check`

**Trigger:** A ticket is a modification to an existing tool or system.

**What it does:**
- Identify prior behavior that should not have changed
- Run the same inputs that were verified in the previous sign-off
- Confirm outputs match prior accepted behavior
- Flag any regression as a blocker before testing new acceptance criteria

**Why a skill:** only applies to modification tickets, not new builds. Separate from standard acceptance testing.
