#!/usr/bin/env bash
# gen-claude-agents.sh
#
# Generates .claude/agents/<name>.md from agents/<name>/AGENTS.md + SOUL.md
# Source of truth: agents/
# Output: .claude/agents/
#
# Usage: ./scripts/gen-claude-agents.sh

set -euo pipefail

AGENTS_DIR="agents"
OUTPUT_DIR=".claude/agents"

mkdir -p "$OUTPUT_DIR"

default_tools() {
  case "$1" in
    pm)                echo "Read, Write, Edit, Glob, Grep, TodoWrite, Agent, WebSearch" ;;
    platform-engineer) echo "Read, Write, Edit, Glob, Grep, Bash, TodoWrite, Agent, WebSearch" ;;
    qa)                echo "Read, Glob, Grep, Bash, TodoWrite, Agent" ;;
    *)                 echo "Read, Write, Edit, Glob, Grep, Bash, TodoWrite, Agent" ;;
  esac
}

for agent_dir in "$AGENTS_DIR"/*/; do
  name=$(basename "$agent_dir")
  agents_file="$agent_dir/AGENTS.md"
  soul_file="$agent_dir/SOUL.md"

  if [[ ! -f "$agents_file" ]]; then
    echo "Skipping $name: no AGENTS.md found"
    continue
  fi

  # Extract lines 5-7 after ## Mission (skip blank line, grab content lines)
  description=$(awk '
    /^## Mission/ { flag=1; next }
    flag && /^(---|##)/ { exit }
    flag && /[[:alpha:]]/ { printf "%s ", $0 }
  ' "$agents_file" | sed 's/  */ /g; s/ $//')

  # Use TOOLS file in agent dir if present, otherwise use defaults
  tools_file="$agent_dir/TOOLS"
  if [[ -f "$tools_file" ]]; then
    tools=$(cat "$tools_file")
  else
    tools=$(default_tools "$name")
  fi

  output_file="$OUTPUT_DIR/$name.md"

  {
    echo "---"
    echo "name: $name"
    echo "description: $description"
    echo "model: claude-opus-4-6"
    echo "tools: [$tools]"
    echo "---"
    echo ""
    cat "$agents_file"
    if [[ -f "$soul_file" ]]; then
      echo ""
      echo "---"
      echo ""
      cat "$soul_file"
    fi
  } > "$output_file"

  echo "Generated: $output_file"
done

echo ""
echo "Done. Agents written to $OUTPUT_DIR/"
echo "Re-run any time agents/ content changes."
