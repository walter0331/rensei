#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
OUTPUT_ROOT="$SCRIPT_DIR/generated/codex-local"
PLAN_PATH="$OUTPUT_ROOT/provisioning/create-agents.plan.json"
PREVIEW_PATH="$OUTPUT_ROOT/provisioning/apply-preview.json"
RESULTS_PATH="$OUTPUT_ROOT/provisioning/last-apply.json"

MODE="dry-run"
BASE_URL=""
COMPANY_ID=""
API_TOKEN=""

usage() {
  cat <<'EOF'
Usage:
  bash adapters/paperclip/apply-provisioning-plan.sh [--plan <path>] [--base-url <url>] [--company-id <id>] [--api-token <token>] [--apply]

Defaults to dry-run preview mode.
Use --apply to perform live Paperclip API calls.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --plan)
      PLAN_PATH="$2"
      shift 2
      ;;
    --base-url)
      BASE_URL="$2"
      shift 2
      ;;
    --company-id)
      COMPANY_ID="$2"
      shift 2
      ;;
    --api-token)
      API_TOKEN="$2"
      shift 2
      ;;
    --apply)
      MODE="apply"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

[[ -f "$PLAN_PATH" ]] || {
  echo "Missing provisioning plan: $PLAN_PATH" >&2
  echo "Run bash adapters/paperclip/gen-provisioning-payloads.sh first." >&2
  exit 1
}

mkdir -p "$(dirname "$PREVIEW_PATH")"

if [[ "$MODE" == "apply" ]]; then
  [[ -n "$BASE_URL" ]] || {
    echo "--base-url is required in apply mode." >&2
    exit 1
  }
  [[ -n "$COMPANY_ID" ]] || {
    echo "--company-id is required in apply mode." >&2
    exit 1
  }
  [[ -n "$API_TOKEN" ]] || {
    echo "--api-token is required in apply mode." >&2
    exit 1
  }
fi

python3 - "$PLAN_PATH" "$PREVIEW_PATH" "$RESULTS_PATH" "$MODE" "$BASE_URL" "$COMPANY_ID" "$API_TOKEN" <<'PY'
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

plan_path = Path(sys.argv[1])
preview_path = Path(sys.argv[2])
results_path = Path(sys.argv[3])
mode = sys.argv[4]
base_url = sys.argv[5].rstrip("/")
company_id = sys.argv[6]
api_token = sys.argv[7]

plan = json.loads(plan_path.read_text())
operations = sorted(plan["operations"], key=lambda op: op["order"])
ref_ids = {}
preview = {"generatedFromPlan": str(plan_path.resolve()), "mode": mode, "operations": []}
results = {"generatedFromPlan": str(plan_path.resolve()), "mode": mode, "applied": []}

pattern = re.compile(r"\{\{refs\.([^.]+)\.id\}\}")

def substitute(value):
    if isinstance(value, dict):
        return {k: substitute(v) for k, v in value.items()}
    if isinstance(value, list):
        return [substitute(v) for v in value]
    if not isinstance(value, str):
        return value

    def repl(match):
        ref = match.group(1)
        return ref_ids.get(ref, match.group(0))

    return pattern.sub(repl, value)

for op in operations:
    endpoint = op["endpoint"].replace("{companyId}", company_id or "{companyId}")
    body = substitute(op["requestBody"])
    preview["operations"].append(
        {
            "ref": op["ref"],
            "order": op["order"],
            "method": "POST",
            "url": f"{base_url}{endpoint}" if base_url else endpoint,
            "dependsOnRefs": op.get("dependsOnRefs", []),
            "requestBody": body,
        }
    )

    if mode != "apply":
        continue

    request = urllib.request.Request(
        f"{base_url}{endpoint}",
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_token}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request) as response:
            response_body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        results["applied"].append(
            {
                "ref": op["ref"],
                "status": "error",
                "httpStatus": exc.code,
                "responseBody": error_body,
            }
        )
        results_path.write_text(json.dumps(results, indent=2) + "\n")
        raise SystemExit(f"Apply failed for {op['ref']}: HTTP {exc.code}")

    agent_id = response_body.get("id")
    if agent_id:
        ref_ids[op["ref"]] = agent_id

    results["applied"].append(
        {
            "ref": op["ref"],
            "status": "created",
            "agentId": agent_id,
            "responseBody": response_body,
        }
    )

preview_path.write_text(json.dumps(preview, indent=2) + "\n")

if mode == "apply":
    results["resolvedRefs"] = ref_ids
    results_path.write_text(json.dumps(results, indent=2) + "\n")

print(f"Generated: {preview_path}")
if mode == "apply":
    print(f"Generated: {results_path}")
PY
