#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import re
import subprocess
from urllib.parse import urlparse
from pathlib import Path

from common import OUTPUT_ROOT, load_json, write_json


def substitute(value, ref_ids):
    pattern = re.compile(r"\{\{refs\.([^.]+)\.id\}\}")
    if isinstance(value, dict):
        return {k: substitute(v, ref_ids) for k, v in value.items()}
    if isinstance(value, list):
        return [substitute(v, ref_ids) for v in value]
    if not isinstance(value, str):
        return value
    return pattern.sub(lambda m: ref_ids.get(m.group(1), m.group(0)), value)


def is_local_base_url(base_url: str) -> bool:
    if not base_url:
        return False
    parsed = urlparse(base_url)
    host = parsed.hostname
    return host in {"localhost", "127.0.0.1"}


def parse_endpoint(endpoint: str) -> tuple[str, str]:
    parts = endpoint.strip().split(None, 1)
    if len(parts) == 2 and parts[0].isalpha() and parts[1].startswith("/"):
        return parts[0].upper(), parts[1]
    return "POST", endpoint.strip()


def run_curl_json(method: str, url: str, body: dict, api_token: str) -> tuple[int, str]:
    command = [
        "curl",
        "-sS",
        "-X",
        method,
        "-H",
        "Content-Type: application/json",
        url,
        "--data-binary",
        json.dumps(body),
        "--write-out",
        "\n%{http_code}",
    ]
    if api_token:
        command[6:6] = ["-H", f"Authorization: Bearer {api_token}"]

    completed = subprocess.run(command, capture_output=True, text=True)
    if completed.returncode != 0:
        raise SystemExit(
            f"Apply failed for live request to {url}: curl exited {completed.returncode}\n{completed.stderr.strip()}"
        )

    payload, _, status_text = completed.stdout.rpartition("\n")
    try:
        status_code = int(status_text.strip())
    except ValueError as exc:
        raise SystemExit(f"Apply failed for live request to {url}: could not parse HTTP status from curl output.") from exc
    return status_code, payload


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", default=str(OUTPUT_ROOT / "provisioning" / "create-agents.plan.json"))
    parser.add_argument("--base-url", default="")
    parser.add_argument("--company-id", default="")
    parser.add_argument("--api-token", default="")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    plan_path = Path(args.plan)
    if not plan_path.exists():
        raise SystemExit(f"Missing provisioning plan: {plan_path}")
    if args.apply and (not args.base_url or not args.company_id):
        raise SystemExit("--base-url and --company-id are required in apply mode.")
    if args.apply and not is_local_base_url(args.base_url) and not args.api_token:
        raise SystemExit("--api-token is required in apply mode for non-local Paperclip targets.")

    preview_path = OUTPUT_ROOT / "provisioning" / "apply-preview.json"
    results_path = OUTPUT_ROOT / "provisioning" / "last-apply.json"
    plan = load_json(plan_path)
    operations = sorted(plan["operations"], key=lambda op: op["order"])
    ref_ids = {}
    preview = {"generatedFromPlan": str(plan_path.resolve()), "mode": "apply" if args.apply else "dry-run", "operations": []}
    results = {"generatedFromPlan": str(plan_path.resolve()), "mode": "apply", "applied": []}

    for op in operations:
        method, endpoint_path = parse_endpoint(op["endpoint"])
        endpoint = endpoint_path.replace("{companyId}", args.company_id or "{companyId}")
        body = substitute(op["requestBody"], ref_ids)
        url = f"{args.base_url.rstrip('/')}{endpoint}" if args.base_url else endpoint
        preview["operations"].append({
            "ref": op["ref"],
            "order": op["order"],
            "method": method,
            "url": url,
            "dependsOnRefs": op.get("dependsOnRefs", []),
            "requestBody": body
        })
        if not args.apply:
            continue

        status_code, response_text = run_curl_json(method, url, body, args.api_token)
        if status_code >= 400:
            results["applied"].append(
                {
                    "ref": op["ref"],
                    "status": "error",
                    "httpStatus": status_code,
                    "responseBody": response_text,
                }
            )
            write_json(results_path, results)
            raise SystemExit(f"Apply failed for {op['ref']}: HTTP {status_code}")

        try:
            response_body = json.loads(response_text) if response_text.strip() else {}
        except json.JSONDecodeError:
            response_body = {"raw": response_text}

        agent_id = response_body.get("id")
        if agent_id:
            ref_ids[op["ref"]] = agent_id
        results["applied"].append({"ref": op["ref"], "status": "created", "agentId": agent_id, "responseBody": response_body})

    write_json(preview_path, preview)
    print(f"Generated: {preview_path}")
    if args.apply:
        results["resolvedRefs"] = ref_ids
        write_json(results_path, results)
        print(f"Generated: {results_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
