# Skills to Create

These workflows are too procedural for AGENTS.md or SOUL.md.
Each should become its own SKILL.md in a portable skills directory usable from Codex first.

---

## 1. `interface-contract-design`

**Trigger:** Starting any new tool or context system implementation.

**What it does:**
- Define the input schema (types, required fields, constraints)
- Define the output schema (types, guarantees, failure modes)
- Define error behavior (what happens on malformed input, oversize input, timeout)
- Produce the contract doc before touching implementation

**Why a skill:** must always happen first, but the process varies by tool type. Not always-on.

---

## 2. `context-system-build`

**Trigger:** Ticket to implement a context compression, routing, or caching system.

**What it does:**
- Map the input context and classify what to keep, compress, or drop
- Define compression rules and lossy trade-off policy
- Implement with token cost accounting per path
- Write test surface: oversized input, empty input, malformed input, edge cases

**Why a skill:** core domain SOP. Complex enough to need its own checklist. Too procedural for permanent files.

---

## 3. `prompt-tool-scaffold`

**Trigger:** Ticket to build a new prompt-driven generation tool.

**What it does:**
- Define output schema before writing the prompt
- Design the prompt as a versioned artifact
- Add schema enforcement (structured output, validation layer)
- Handle failure modes: hallucination, schema drift, truncation, refusal
- Produce test cases: valid input, schema boundary cases, adversarial input

**Why a skill:** generation tools have a distinct build pattern from standard code. Needs its own SOP.

---

## 4. `token-budget-analysis`

**Trigger:** Before shipping any context tool or generation pipeline.

**What it does:**
- Model token cost for each input/output path
- Identify the worst-case path and its token ceiling
- Flag any path that exceeds the defined budget
- Propose compression or truncation strategy if budget is exceeded

**Why a skill:** quantitative analysis step. Runs as a gate before ticket completion.

---

## 5. `test-surface-handoff`

**Trigger:** Implementation is complete; preparing to hand off to QA.

**What it does:**
- Enumerate what QA should verify against the acceptance criteria
- Provide sample inputs and expected outputs
- List known edge cases and failure modes
- Describe any known limitations or deferred behavior

**Why a skill:** structured handoff process. Prevents QA from having to reverse-engineer test cases.

---

## 6. `agent-integration-check`

**Trigger:** A new tool or system is being integrated with Codex workflows, another agent, or a future orchestration layer.

**What it does:**
- Verify the tool's interface matches what the consuming agent expects
- Check runtime compatibility assumptions (stateless vs. stateful behavior, invocation pattern, handoff shape)
- Confirm budget enforcement hooks are in place
- Document the integration point for future maintainers

**Why a skill:** integration-specific checklist. Context and steps vary by consuming agent.

---

## 7. `prompt-versioning`

**Trigger:** Modifying or releasing a new version of a prompt-driven tool.

**What it does:**
- Version the prompt artifact with a changelog entry
- Regression test against prior expected outputs
- Document what changed and why
- Flag downstream agents that depend on this prompt

**Why a skill:** release management for prompt artifacts. Distinct from code versioning workflows.
