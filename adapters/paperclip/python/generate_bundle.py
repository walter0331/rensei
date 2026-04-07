#!/usr/bin/env python3

from __future__ import annotations

import sys

from common import AGENTS_DIR, OUTPUT_ROOT, ensure_absolute_workspace, load_roles, paperclip_role, tools_text, write_json


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 adapters/paperclip/python/generate_bundle.py /absolute/workspace/path", file=sys.stderr)
        return 1

    workspace = ensure_absolute_workspace(argv[1])
    instructions_dir = OUTPUT_ROOT / "instructions"
    configs_dir = OUTPUT_ROOT / "configs"
    instructions_dir.mkdir(parents=True, exist_ok=True)
    configs_dir.mkdir(parents=True, exist_ok=True)

    for role in load_roles():
        role_ref = role["ref"]
        bundle_dir = instructions_dir / role_ref
        bundle_dir.mkdir(parents=True, exist_ok=True)
        instructions_path = bundle_dir / "AGENTS.md"
        soul_path = bundle_dir / "SOUL.md"
        tools_path = bundle_dir / "TOOLS.md"
        config_path = configs_dir / f"{role_ref}.json"
        (bundle_dir / "AGENTS.md").write_text((AGENTS_DIR / role_ref / "AGENTS.md").read_text())
        (bundle_dir / "SOUL.md").write_text((AGENTS_DIR / role_ref / "SOUL.md").read_text())
        tools_path.write_text(tools_text(role_ref))
        config = {
            "name": role["displayName"],
            "role": paperclip_role(role_ref),
            "title": role["title"],
            "capabilities": role["capabilities"],
            "adapterType": "codex_local",
            "adapterConfig": {
                "command": "codex",
                "cwd": str(workspace),
                "instructionsFilePath": str(instructions_path.resolve()),
                "instructionsRootPath": str(bundle_dir.resolve()),
                "instructionsEntryFile": "AGENTS.md",
                "instructionsBundleMode": "managed",
                "model": "gpt-5.3-codex",
                "modelReasoningEffort": role["reasoning"],
                "search": role["search"],
                "promptTemplate": "You are {{agent.name}}. Continue your assigned Paperclip work in the project workspace.",
                "dangerouslyBypassApprovalsAndSandbox": False,
                "extraArgs": [],
                "env": {"OPENAI_API_KEY": "${secrets.openai_key}"},
                "timeoutSec": role["timeoutSec"],
                "graceSec": 20
            },
            "contextMode": "thin",
            "budgetMonthlyCents": role["budgetMonthlyCents"],
            "description": role["description"]
        }
        write_json(config_path, config)
        print(f"Generated: {instructions_path}")
        print(f"Generated: {soul_path}")
        print(f"Generated: {tools_path}")
        print(f"Generated: {config_path}")

    print()
    print(f"Paperclip codex_local bundle written to {OUTPUT_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
