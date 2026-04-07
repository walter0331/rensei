#!/usr/bin/env python3

from __future__ import annotations

from common import OUTPUT_ROOT, ROLE_ORDER, load_json, load_roles

REQUIRED_ROLE_KEYS = {
    "ref", "title", "displayName", "capabilities", "reasoning", "search",
    "timeoutSec", "budgetMonthlyCents", "reportsToRef", "runtimeLoop", "icon", "permissions"
}


def main() -> int:
    for role in load_roles():
        missing = REQUIRED_ROLE_KEYS - set(role.keys())
        if missing:
            raise SystemExit(f"Role {role.get('ref', '<unknown>')} missing keys: {sorted(missing)}")

    for role_ref in ROLE_ORDER:
        config_path = OUTPUT_ROOT / "configs" / f"{role_ref}.json"
        instructions_path = OUTPUT_ROOT / "instructions" / role_ref / "AGENTS.md"
        soul_path = OUTPUT_ROOT / "instructions" / role_ref / "SOUL.md"
        tools_path = OUTPUT_ROOT / "instructions" / role_ref / "TOOLS.md"
        if not config_path.exists():
            raise SystemExit(f"Missing generated config: {config_path}")
        if not instructions_path.exists():
            raise SystemExit(f"Missing generated instructions: {instructions_path}")
        if not soul_path.exists():
            raise SystemExit(f"Missing generated soul bundle file: {soul_path}")
        if not tools_path.exists():
            raise SystemExit(f"Missing generated tools bundle file: {tools_path}")
        config = load_json(config_path)
        if config.get("adapterType") != "codex_local":
            raise SystemExit(f"Unexpected adapterType in {config_path}")

    for path in [
        OUTPUT_ROOT / "org" / "agents.seed.json",
        OUTPUT_ROOT / "provisioning" / "create-agents.plan.json",
        OUTPUT_ROOT / "provisioning" / "apply-preview.json",
        OUTPUT_ROOT / "workflow" / "issues.sync-plan.json",
    ]:
        if not path.exists():
            raise SystemExit(f"Missing generated artifact: {path}")

    print("Validation passed for role metadata and generated Paperclip adapter artifacts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
