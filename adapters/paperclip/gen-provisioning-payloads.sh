#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
OUTPUT_ROOT="$SCRIPT_DIR/generated/codex-local"
ORG_SEED_PATH="$OUTPUT_ROOT/org/agents.seed.json"
PROVISIONING_DIR="$OUTPUT_ROOT/provisioning"
PLAN_PATH="$PROVISIONING_DIR/create-agents.plan.json"

if [[ ! -f "$ORG_SEED_PATH" ]]; then
  echo "Missing org seed: $ORG_SEED_PATH" >&2
  echo "Run bash adapters/paperclip/gen-org-seed.sh /absolute/workspace/path first." >&2
  exit 1
fi

mkdir -p "$PROVISIONING_DIR"

python3 - "$ORG_SEED_PATH" "$PLAN_PATH" <<'PY'
import json
import sys
from pathlib import Path

seed_path = Path(sys.argv[1])
plan_path = Path(sys.argv[2])

seed = json.loads(seed_path.read_text())
agents = seed["agents"]
index = {agent["ref"]: agent for agent in agents}

for agent in agents:
    manager_ref = agent.get("reportsToRef")
    if manager_ref is not None and manager_ref not in index:
        raise SystemExit(f"Unknown reportsToRef '{manager_ref}' for {agent['ref']}")

def request_body(agent):
    body = {
        "name": agent["name"],
        "role": agent["role"],
        "title": agent["title"],
        "capabilities": agent["capabilities"],
        "adapterType": agent["adapterType"],
        "adapterConfig": {
            "adapter": "codex_local",
            "configPath": agent["adapterConfigPath"],
            "instructionsFilePath": agent["instructionsFilePath"],
        },
        "budgetMonthlyCents": agent["budgetMonthlyCents"],
        "runtimeConfig": agent["runtimeConfig"],
        "permissions": agent["permissions"],
        "metadata": agent["metadata"],
    }

    if agent.get("reportsToRef") is None:
        body["reportsTo"] = None
    else:
        body["reportsTo"] = f"{{{{refs.{agent['reportsToRef']}.id}}}}"

    return body

def sort_key(agent):
    return (0 if agent.get("reportsToRef") is None else 1, agent["ref"])

operations = []
for order, agent in enumerate(sorted(agents, key=sort_key), start=1):
    op = {
        "ref": agent["ref"],
        "order": order,
        "endpoint": "POST /api/companies/{companyId}/agents",
        "dependsOnRefs": [] if agent.get("reportsToRef") is None else [agent["reportsToRef"]],
        "requestBody": request_body(agent),
    }
    operations.append(op)

plan = {
    "generatedBy": "adapters/paperclip/gen-provisioning-payloads.sh",
    "sourceOrgSeedPath": str(seed_path.resolve()),
    "notes": [
        "This file is generated for offline review before any live Paperclip API call.",
        "Replace {companyId} in the endpoint with a real Paperclip company ID.",
        "Resolve {{refs.<ref>.id}} placeholders using IDs returned by earlier create-agent responses.",
    ],
    "operations": operations,
}

plan_path.write_text(json.dumps(plan, indent=2) + "\n")
print(f"Generated: {plan_path}")
PY
