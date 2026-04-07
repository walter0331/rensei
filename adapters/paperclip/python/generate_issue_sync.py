#!/usr/bin/env python3

from __future__ import annotations

from common import REPO_ROOT, first_line, ticket_section, write_json

STATUS_MAP = {"open": "todo", "in-progress": "in_progress", "in_progress": "in_progress", "closed": "done", "blocked": "blocked"}
PRIORITY_MAP = {"pm": "high", "platform-engineer": "high", "qa": "medium"}
AGENT_REF_MAP = {"pm": "pm", "platform-engineer": "platform-engineer", "qa": "qa"}


def compact(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip().splitlines()).strip()


def main() -> int:
    tickets_dir = REPO_ROOT / "ops" / "tickets"
    handoffs_dir = REPO_ROOT / "ops" / "handoffs"
    qa_dir = REPO_ROOT / "ops" / "qa"
    plan_path = REPO_ROOT / "adapters" / "paperclip" / "generated" / "codex-local" / "workflow" / "issues.sync-plan.json"
    operations = []

    for ticket_path in sorted(tickets_dir.glob("T-*.md")):
        text = ticket_path.read_text()
        ticket_ref = ticket_path.stem
        title = text.splitlines()[0].replace("# ", "", 1).strip()
        assignee = first_line(text, "Assignee") or "pm"
        status = (first_line(text, "Status") or "open").lower().replace(" ", "-")
        goal = ticket_section(text, "Goal") or ""
        scope = ticket_section(text, "Scope") or ""
        context = ticket_section(text, "Context Package") or ""
        acceptance = ticket_section(text, "Acceptance Criteria") or ""

        description_parts = [f"Source ticket: {ticket_path.resolve()}", "", "Goal:", compact(goal)]
        if scope:
            description_parts.extend(["", "Scope:", compact(scope)])
        if context:
            description_parts.extend(["", "Context Package:", compact(context)])
        if acceptance:
            description_parts.extend(["", "Acceptance Criteria:", compact(acceptance)])

        operations.append({
            "ref": ticket_ref,
            "kind": "issue.create",
            "endpoint": "POST /api/companies/{companyId}/issues",
            "requestBody": {
                "title": title,
                "description": "\n".join(description_parts).strip(),
                "status": STATUS_MAP.get(status, "todo"),
                "priority": PRIORITY_MAP.get(assignee, "medium"),
                "assigneeAgentId": f"{{{{agents.{AGENT_REF_MAP.get(assignee, 'pm')}.id}}}}"
            }
        })

        handoff_path = handoffs_dir / f"{ticket_ref}.md"
        if handoff_path.exists():
            operations.append({
                "ref": f"{ticket_ref}.handoff",
                "kind": "issue.comment",
                "dependsOnRefs": [ticket_ref],
                "endpoint": f"POST /api/issues/{{{{issues.{ticket_ref}.id}}}}/comments",
                "requestBody": {"body": f"Engineer handoff synced from `{handoff_path.resolve()}`.\n\n{handoff_path.read_text().strip()}"}
            })

        qa_path = qa_dir / f"{ticket_ref}.md"
        if qa_path.exists():
            operations.append({
                "ref": f"{ticket_ref}.qa",
                "kind": "issue.comment",
                "dependsOnRefs": [ticket_ref],
                "endpoint": f"POST /api/issues/{{{{issues.{ticket_ref}.id}}}}/comments",
                "requestBody": {"body": f"QA report synced from `{qa_path.resolve()}`.\n\n{qa_path.read_text().strip()}"}
            })

    write_json(plan_path, {
        "generatedBy": "adapters/paperclip/gen-issue-sync-plan.sh",
        "notes": [
            "This file maps the repo's ticket, handoff, and QA artifacts into Paperclip issue operations.",
            "Replace {companyId} with a real Paperclip company ID before live sync.",
            "Resolve {{agents.<ref>.id}} and {{issues.<ticket>.id}} placeholders during apply."
        ],
        "operations": operations
    })
    print(f"Generated: {plan_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
