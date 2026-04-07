#!/usr/bin/env python3

from __future__ import annotations

import sys

from common import OUTPUT_ROOT, ensure_absolute_workspace, load_roles, paperclip_role, write_json
from generate_bundle import main as generate_bundle_main


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 adapters/paperclip/python/generate_org_seed.py /absolute/workspace/path", file=sys.stderr)
        return 1

    workspace = ensure_absolute_workspace(argv[1])
    generate_bundle_main(["generate_bundle.py", str(workspace)])

    seed_path = OUTPUT_ROOT / "org" / "agents.seed.json"
    agents = []
    for role in load_roles():
        role_ref = role["ref"]
        agents.append(
            {
                "ref": role_ref,
                "name": role["displayName"],
                "role": paperclip_role(role_ref),
                "title": role["title"],
                "icon": role["icon"],
                "reportsToRef": role["reportsToRef"],
                "capabilities": role["capabilities"],
                "description": role["description"],
                "adapterType": "codex_local",
                "adapterConfigPath": str((OUTPUT_ROOT / "configs" / f"{role_ref}.json").resolve()),
                "instructionsFilePath": str((OUTPUT_ROOT / "instructions" / f"{role_ref}.md").resolve()),
                "budgetMonthlyCents": role["budgetMonthlyCents"],
                "runtimeConfig": {
                    "schedule": {"enabled": False, "intervalSec": 0, "maxConcurrentRuns": 1},
                    "loop": role["runtimeLoop"]
                },
                "permissions": role["permissions"],
                "metadata": {
                    "source": "rensai",
                    "adapterPreset": "codex-local",
                    "generatedFromRolePath": role["agentsFile"].replace("/AGENTS.md", "")
                }
            }
        )

    write_json(seed_path, {
        "generatedBy": "adapters/paperclip/gen-org-seed.sh",
        "workspacePath": str(workspace),
        "notes": [
            "This file is generated from authored role assets in agents/.",
            "reportsToRef uses role keys instead of live Paperclip agent IDs.",
            "Resolve reportsToRef to real Paperclip agent IDs during company-specific provisioning."
        ],
        "agents": agents
    })
    print(f"Generated: {seed_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
