#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import os
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from common import OUTPUT_ROOT, REPO_ROOT, load_json, write_json

try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover - optional dependency fallback is explicit
    yaml = None


ROLE_BY_REF = {
    "pm": "pm",
    "platform-engineer": "engineer",
    "qa": "qa",
}


def request_json(
    method: str,
    url: str,
    api_token: str,
    body: dict[str, Any] | None = None,
) -> Any:
    headers = {"Content-Type": "application/json"}
    if api_token:
        headers["Authorization"] = f"Bearer {api_token}"
    payload = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=payload, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request) as response:
            raw = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"{method} {url} failed: HTTP {exc.code} {detail}")
    except urllib.error.URLError as exc:
        raise SystemExit(f"{method} {url} failed: {exc.reason}")
    if not raw:
        return None
    return json.loads(raw)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync missing Renzai project agents into an existing Paperclip org and enforce PM reporting links."
    )
    parser.add_argument("--org", required=True, help="Existing Paperclip company/org ID.")
    parser.add_argument("--config", required=True, help="Path to team config file (.yaml/.yml/.json).")
    parser.add_argument("--base-url", default=os.getenv("PAPERCLIP_API_URL", "http://127.0.0.1:3100"))
    parser.add_argument("--api-token", default=os.getenv("PAPERCLIP_API_KEY", ""))
    parser.add_argument("--workspace", default=str(REPO_ROOT), help="Absolute workspace path for generation inputs.")
    return parser.parse_args()


def load_config(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Missing config file: {path}")
    if path.suffix.lower() == ".json":
        return json.loads(path.read_text())
    if path.suffix.lower() not in {".yaml", ".yml"}:
        raise SystemExit("Config must use .json, .yaml, or .yml")
    if yaml is None:
        raise SystemExit("YAML support is unavailable. Install PyYAML or use a JSON config.")
    data = yaml.safe_load(path.read_text())  # type: ignore[union-attr]
    if not isinstance(data, dict):
        raise SystemExit("Config root must be a mapping/object.")
    return data


def run_offline_generation(workspace: Path) -> None:
    if not workspace.is_absolute():
        raise SystemExit(f"Workspace path must be absolute: {workspace}")
    subprocess.run(
        ["bash", str(REPO_ROOT / "adapters" / "paperclip" / "provision-offline.sh"), str(workspace)],
        check=True,
    )


def desired_from_plan() -> dict[str, dict[str, Any]]:
    plan_path = OUTPUT_ROOT / "provisioning" / "create-agents.plan.json"
    plan = load_json(plan_path)
    desired: dict[str, dict[str, Any]] = {}
    for op in plan["operations"]:
        ref = op["ref"]
        if ref in {"pm", "platform-engineer", "qa"}:
            desired[ref] = op["requestBody"]
    missing = {"pm", "platform-engineer", "qa"} - set(desired)
    if missing:
        raise SystemExit(f"Provisioning plan is missing role refs: {', '.join(sorted(missing))}")
    return desired


def exact_name_match(agents: list[dict[str, Any]], name: str) -> list[dict[str, Any]]:
    return [agent for agent in agents if agent.get("name") == name]


def select_pm_agent(
    agents: list[dict[str, Any]],
    desired_pm_name: str,
    config_pm_name: str,
) -> dict[str, Any]:
    if config_pm_name:
        matches = exact_name_match(agents, config_pm_name)
        if len(matches) == 1:
            if matches[0].get("role") != "pm":
                raise SystemExit(f"Configured PM '{config_pm_name}' exists but role is not pm.")
            return matches[0]
        if not matches:
            raise SystemExit(f"Configured PM '{config_pm_name}' was not found in org.")
        raise SystemExit(f"Configured PM name '{config_pm_name}' is ambiguous.")

    desired_matches = exact_name_match(agents, desired_pm_name)
    desired_pm_matches = [agent for agent in desired_matches if agent.get("role") == "pm"]
    if len(desired_pm_matches) == 1:
        return desired_pm_matches[0]

    pm_agents = [agent for agent in agents if agent.get("role") == "pm"]
    if len(pm_agents) == 1:
        return pm_agents[0]
    raise SystemExit(
        "Unable to resolve PM agent uniquely. Set agents.pm.name in config to disambiguate."
    )


def validate_agent_shape(ref: str, role: str, agent: dict[str, Any]) -> None:
    actual_role = agent.get("role")
    if actual_role != role:
        raise SystemExit(
            f"Agent selected for {ref} has role '{actual_role}', expected '{role}'."
        )


def main() -> int:
    args = parse_args()
    config_path = Path(args.config).expanduser().resolve()
    workspace = Path(args.workspace).expanduser().resolve()
    config = load_config(config_path)
    run_offline_generation(workspace)
    desired = desired_from_plan()

    configured_agents = config.get("agents", {})
    if configured_agents is None:
        configured_agents = {}
    if not isinstance(configured_agents, dict):
        raise SystemExit("Config field 'agents' must be a mapping if provided.")

    base_url = args.base_url.rstrip("/")
    agents_url = f"{base_url}/api/companies/{args.org}/agents"
    org_agents = request_json("GET", agents_url, args.api_token)
    if not isinstance(org_agents, list):
        raise SystemExit("Unexpected agents API response shape.")

    config_pm_name = (
        configured_agents.get("pm", {}).get("name", "")
        if isinstance(configured_agents.get("pm"), dict)
        else ""
    )
    pm_agent = select_pm_agent(org_agents, desired["pm"]["name"], config_pm_name)
    pm_id = pm_agent["id"]

    summary: dict[str, Any] = {
        "orgId": args.org,
        "baseUrl": base_url,
        "configPath": str(config_path),
        "workspace": str(workspace),
        "pm": {"id": pm_id, "name": pm_agent.get("name"), "role": pm_agent.get("role")},
        "actions": [],
    }

    for ref in ("platform-engineer", "qa"):
        expected_role = ROLE_BY_REF[ref]
        configured_name = ""
        configured_entry = configured_agents.get(ref)
        if isinstance(configured_entry, dict):
            configured_name = str(configured_entry.get("name", "")).strip()
        target_name = configured_name or desired[ref]["name"]

        matches = exact_name_match(org_agents, target_name)
        if len(matches) > 1:
            raise SystemExit(
                f"Agent name '{target_name}' is ambiguous for {ref}. Use unique names."
            )

        if matches:
            agent = matches[0]
            validate_agent_shape(ref, expected_role, agent)
            if agent.get("reportsTo") != pm_id:
                patch_url = f"{base_url}/api/agents/{agent['id']}"
                request_json("PATCH", patch_url, args.api_token, {"reportsTo": pm_id})
                summary["actions"].append(
                    {
                        "ref": ref,
                        "action": "updated-reportsTo",
                        "agentId": agent["id"],
                        "name": agent.get("name"),
                        "oldReportsTo": agent.get("reportsTo"),
                        "newReportsTo": pm_id,
                    }
                )
            else:
                summary["actions"].append(
                    {
                        "ref": ref,
                        "action": "noop-existing",
                        "agentId": agent["id"],
                        "name": agent.get("name"),
                        "reportsTo": agent.get("reportsTo"),
                    }
                )
            continue

        request_body = dict(desired[ref])
        request_body["reportsTo"] = pm_id
        created = request_json("POST", agents_url, args.api_token, request_body)
        created_id = created.get("id")
        summary["actions"].append(
            {
                "ref": ref,
                "action": "created",
                "agentId": created_id,
                "name": request_body.get("name"),
                "reportsTo": pm_id,
            }
        )
        if created_id:
            org_agents.append({**request_body, "id": created_id})

    report_path = OUTPUT_ROOT / "provisioning" / "sync-existing-org.last-run.json"
    write_json(report_path, summary)
    print(f"Synced existing org: {args.org}")
    print(f"PM reused: {pm_agent.get('name')} ({pm_id})")
    for action in summary["actions"]:
        print(f"- {action['ref']}: {action['action']}")
    print(f"Report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
