#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
REPO_ROOT=$(cd "$SCRIPT_DIR/../.." && pwd)
AGENTS_DIR="$REPO_ROOT/agents"
OUTPUT_ROOT="$SCRIPT_DIR/generated/codex-local"
ORG_DIR="$OUTPUT_ROOT/org"
SEED_PATH="$ORG_DIR/agents.seed.json"

source "$SCRIPT_DIR/lib/role-metadata.sh"

WORKSPACE_PATH="${1:-}"

if [[ -z "$WORKSPACE_PATH" ]]; then
  echo "Usage: bash adapters/paperclip/gen-org-seed.sh /absolute/workspace/path" >&2
  exit 1
fi

if [[ "${WORKSPACE_PATH#/}" == "$WORKSPACE_PATH" ]]; then
  echo "Workspace path must be absolute: $WORKSPACE_PATH" >&2
  exit 1
fi

bash "$SCRIPT_DIR/gen-codex-local-bundle.sh" "$WORKSPACE_PATH" >/dev/null

mkdir -p "$ORG_DIR"

ROLE_ORDER=(pm platform-engineer qa)

{
  echo "{"
  echo '  "generatedBy": "adapters/paperclip/gen-org-seed.sh",'
  echo "  \"workspacePath\": \"$(json_escape "$WORKSPACE_PATH")\","
  echo '  "notes": ['
  echo '    "This file is generated from authored role assets in agents/.",'
  echo '    "reportsToRef uses role keys instead of live Paperclip agent IDs.",'
  echo '    "Resolve reportsToRef to real Paperclip agent IDs during company-specific provisioning."'
  echo '  ],'
  echo '  "agents": ['

  first=true
  for role in "${ROLE_ORDER[@]}"; do
    agent_dir="$AGENTS_DIR/$role"
    agents_file="$agent_dir/AGENTS.md"

    if [[ ! -f "$agents_file" ]]; then
      continue
    fi

    title=$(title_for_role "$role")
    display_name=$(display_name_for_role "$role")
    capabilities=$(capabilities_for_role "$role")
    description=$(description_from_agents "$agents_file")
    budget_cents=$(budget_for_role "$role")
    reports_to_ref=$(reports_to_ref_for_role "$role")
    runtime_loop=$(runtime_loop_for_role "$role")
    icon=$(icon_for_role "$role")
    config_path="$OUTPUT_ROOT/configs/$role.json"
    instructions_path="$OUTPUT_ROOT/instructions/$role.md"
    permissions=$(permissions_for_role "$role")

    if [[ "$first" == true ]]; then
      first=false
    else
      echo ","
    fi

    {
      echo "    {"
      echo "      \"ref\": \"$role\","
      echo "      \"name\": \"$(json_escape "$display_name")\","
      echo "      \"role\": \"$role\","
      echo "      \"title\": \"$(json_escape "$title")\","
      echo "      \"icon\": \"$(json_escape "$icon")\","
      if [[ "$reports_to_ref" == "null" ]]; then
        echo '      "reportsToRef": null,'
      else
        echo "      \"reportsToRef\": \"$reports_to_ref\","
      fi
      echo "      \"capabilities\": \"$(json_escape "$capabilities")\","
      echo "      \"description\": \"$(json_escape "$description")\","
      echo "      \"adapterType\": \"codex_local\","
      echo "      \"adapterConfigPath\": \"$(json_escape "$config_path")\","
      echo "      \"instructionsFilePath\": \"$(json_escape "$instructions_path")\","
      echo "      \"budgetMonthlyCents\": $budget_cents,"
      echo '      "runtimeConfig": {'
      echo '        "schedule": {'
      echo '          "enabled": false,'
      echo '          "intervalSec": 0,'
      echo '          "maxConcurrentRuns": 1'
      echo '        },'
      echo "        \"loop\": \"$(json_escape "$runtime_loop")\""
      echo '      },'
      echo "      \"permissions\": $permissions,"
      echo '      "metadata": {'
      echo '        "source": "rensai",'
      echo '        "adapterPreset": "codex-local",'
      echo "        \"generatedFromRolePath\": \"$(json_escape "$agent_dir")\""
      echo '      }'
      echo -n '    }'
    }
  done

  echo
  echo '  ]'
  echo '}'
} > "$SEED_PATH"

echo "Generated: $SEED_PATH"
