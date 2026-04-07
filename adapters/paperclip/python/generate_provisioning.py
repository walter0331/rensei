#!/usr/bin/env python3

from __future__ import annotations

import sys

from common import OUTPUT_ROOT, load_json, write_json


def main(argv: list[str]) -> int:
    seed_path = OUTPUT_ROOT / "org" / "agents.seed.json"
    if not seed_path.exists():
        print(f"Missing org seed: {seed_path}", file=sys.stderr)
        print("Run bash adapters/paperclip/gen-org-seed.sh /absolute/workspace/path first.", file=sys.stderr)
        return 1

    seed = load_json(seed_path)
    agents = seed["agents"]
    index = {agent["ref"]: agent for agent in agents}
    for agent in agents:
        manager = agent.get("reportsToRef")
        if manager is not None and manager not in index:
            raise SystemExit(f"Unknown reportsToRef '{manager}' for {agent['ref']}")

    operations = []
    for order, agent in enumerate(sorted(agents, key=lambda x: (0 if x.get("reportsToRef") is None else 1, x["ref"])), start=1):
        operations.append({
            "ref": agent["ref"],
            "order": order,
            "endpoint": "POST /api/companies/{companyId}/agents",
            "dependsOnRefs": [] if agent.get("reportsToRef") is None else [agent["reportsToRef"]],
            "requestBody": {
                "name": agent["name"],
                "role": agent["role"],
                "title": agent["title"],
                "capabilities": agent["capabilities"],
                "adapterType": agent["adapterType"],
                "adapterConfig": {
                    "adapter": "codex_local",
                    "configPath": agent["adapterConfigPath"],
                    "instructionsFilePath": agent["instructionsFilePath"]
                },
                "budgetMonthlyCents": agent["budgetMonthlyCents"],
                "runtimeConfig": agent["runtimeConfig"],
                "permissions": agent["permissions"],
                "metadata": agent["metadata"],
                "reportsTo": None if agent.get("reportsToRef") is None else f"{{{{refs.{agent['reportsToRef']}.id}}}}"
            }
        })

    plan_path = OUTPUT_ROOT / "provisioning" / "create-agents.plan.json"
    write_json(plan_path, {
        "generatedBy": "adapters/paperclip/gen-provisioning-payloads.sh",
        "sourceOrgSeedPath": str(seed_path.resolve()),
        "notes": [
            "This file is generated for offline review before any live Paperclip API call.",
            "Replace {companyId} in the endpoint with a real Paperclip company ID.",
            "Resolve {{refs.<ref>.id}} placeholders using IDs returned by earlier create-agent responses."
        ],
        "operations": operations
    })
    print(f"Generated: {plan_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
