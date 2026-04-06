# Skills to Create

These workflows are too procedural for AGENTS.md or SOUL.md.
Each should become its own SKILL.md in a portable skills directory usable from Codex first.

---

## 1. `ticket-breakdown`

**Trigger:** PM receives a goal or feature request.

**What it does:**
- Decompose the goal into atomic engineer + QA tickets
- Size each ticket to a single verifiable unit of work
- Assign the right agent (engineer or QA)
- Define acceptance criteria per ticket

**Why a skill:** step-by-step reasoning process that varies by goal type. Not always-on.

---

## 2. `context-package`

**Trigger:** Before handing a ticket to engineer or QA.

**What it does:**
- Identify what files, specs, and prior output the agent needs
- Filter out project-wide noise
- Apply compression rules (summarize history, trim large files)
- Output a scoped context block sized to the ticket

**Why a skill:** core competency for this PM role; complex enough to need its own checklist. Critical for context engineering tool development.

---

## 3. `qa-gate`

**Trigger:** Engineer marks a ticket complete; before PM closes it.

**What it does:**
- Route output to QA with original acceptance criteria
- Define edge cases to verify
- Collect QA sign-off or rejection with reason
- On rejection: log finding, create follow-up ticket for engineer

**Why a skill:** approval flow with branching logic. Conditional, not always-on.

---

## 4. `work-cycle-triage`

**Trigger:** PM starts a new coordination cycle in Codex or another runtime.

**What it does:**
- Review status of all open tickets
- Flag anything blocked or overdue
- Decide whether to proceed, retry, or escalate each item
- Update ticket status in the system

**Why a skill:** recurring coordination workflow. Procedural and time-bound, but should not assume one platform.

---

## 5. `scope-guard`

**Trigger:** New work or requirement emerges mid-sprint.

**What it does:**
- Classify the new work as in-scope, out-of-scope, or a new ticket
- If out-of-scope: log it and defer
- If a new ticket: create and prioritize before assigning
- Prevent expanding open ticket scope without a logged decision

**Why a skill:** reactive decision tree. Should not be always-on in permanent files.

---

## 6. `context-tool-spec`

**Trigger:** PM is building or specifying a new context engineering tool.

**What it does:**
- Define what the tool receives as input
- Define what it compresses, caches, routes, or rejects
- Define its output contract (what agents downstream receive)
- Write acceptance criteria for the engineer ticket

**Why a skill:** domain-specific SOP for this team's core product area. Detailed enough to live separately.
