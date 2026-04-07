#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
REPO_ROOT=$(cd "$SCRIPT_DIR/../.." && pwd)
TICKETS_DIR="$REPO_ROOT/ops/tickets"
HANDOFFS_DIR="$REPO_ROOT/ops/handoffs"
QA_DIR="$REPO_ROOT/ops/qa"
OUTPUT_ROOT="$SCRIPT_DIR/generated/codex-local"
PLAN_DIR="$OUTPUT_ROOT/workflow"
PLAN_PATH="$PLAN_DIR/issues.sync-plan.json"

mkdir -p "$PLAN_DIR"

python3 - "$TICKETS_DIR" "$HANDOFFS_DIR" "$QA_DIR" "$PLAN_PATH" <<'PY'
import json
import re
import sys
from pathlib import Path

tickets_dir = Path(sys.argv[1])
handoffs_dir = Path(sys.argv[2])
qa_dir = Path(sys.argv[3])
plan_path = Path(sys.argv[4])

status_map = {
    "open": "todo",
    "in-progress": "in_progress",
    "in_progress": "in_progress",
    "closed": "done",
    "blocked": "blocked",
}

priority_map = {
    "pm": "high",
    "platform-engineer": "high",
    "qa": "medium",
}

agent_ref_map = {
    "pm": "pm",
    "platform-engineer": "platform-engineer",
    "qa": "qa",
}

def section_value(text, heading):
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        return None
    return match.group(1).strip()

def first_line(text, heading):
    value = section_value(text, heading)
    if not value:
        return None
    return value.splitlines()[0].strip()

def compact(text):
    return "\n".join(line.rstrip() for line in text.strip().splitlines()).strip()

operations = []

for ticket_path in sorted(tickets_dir.glob("T-*.md")):
    text = ticket_path.read_text()
    title_line = text.splitlines()[0].strip()
    ticket_ref = ticket_path.stem
    title = title_line.replace("# ", "", 1)
    assignee = first_line(text, "Assignee") or "pm"
    status = (first_line(text, "Status") or "open").lower().replace(" ", "-")
    goal = section_value(text, "Goal") or ""
    scope = section_value(text, "Scope") or ""
    context = section_value(text, "Context Package") or ""
    acceptance = section_value(text, "Acceptance Criteria") or ""

    description_parts = [
        f"Source ticket: {ticket_path}",
        "",
        "Goal:",
        compact(goal),
    ]
    if scope:
        description_parts.extend(["", "Scope:", compact(scope)])
    if context:
        description_parts.extend(["", "Context Package:", compact(context)])
    if acceptance:
        description_parts.extend(["", "Acceptance Criteria:", compact(acceptance)])

    create_body = {
        "title": title,
        "description": "\n".join(description_parts).strip(),
        "status": status_map.get(status, "todo"),
        "priority": priority_map.get(assignee, "medium"),
        "assigneeAgentId": f"{{{{agents.{agent_ref_map.get(assignee, 'pm')}.id}}}}",
    }

    operations.append(
        {
            "ref": ticket_ref,
            "kind": "issue.create",
            "endpoint": "POST /api/companies/{companyId}/issues",
            "requestBody": create_body,
        }
    )

    handoff_path = handoffs_dir / f"{ticket_ref}.md"
    if handoff_path.exists():
        handoff_body = handoff_path.read_text().strip()
        operations.append(
            {
                "ref": f"{ticket_ref}.handoff",
                "kind": "issue.comment",
                "dependsOnRefs": [ticket_ref],
                "endpoint": "POST /api/issues/{{issues." + ticket_ref + ".id}}/comments",
                "requestBody": {
                    "body": f"Engineer handoff synced from `{handoff_path}`.\n\n{handoff_body}"
                },
            }
        )

    qa_path = qa_dir / f"{ticket_ref}.md"
    if qa_path.exists():
        qa_body = qa_path.read_text().strip()
        operations.append(
            {
                "ref": f"{ticket_ref}.qa",
                "kind": "issue.comment",
                "dependsOnRefs": [ticket_ref],
                "endpoint": "POST /api/issues/{{issues." + ticket_ref + ".id}}/comments",
                "requestBody": {
                    "body": f"QA report synced from `{qa_path}`.\n\n{qa_body}"
                },
            }
        )

plan = {
    "generatedBy": "adapters/paperclip/gen-issue-sync-plan.sh",
    "notes": [
        "This file maps the repo's ticket, handoff, and QA artifacts into Paperclip issue operations.",
        "Replace {companyId} with a real Paperclip company ID before live sync.",
        "Resolve {{agents.<ref>.id}} and {{issues.<ticket>.id}} placeholders during apply.",
    ],
    "operations": operations,
}

plan_path.write_text(json.dumps(plan, indent=2) + "\n")
print(f"Generated: {plan_path}")
PY
