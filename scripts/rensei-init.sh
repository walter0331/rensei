#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

usage() {
  cat <<'EOF'
Usage:
  ./scripts/rensei-init.sh init website <target>

Bootstraps the Codex-first PM -> Engineer -> QA runtime into <target>
using the website preset defined in presets/website.toml.
EOF
}

die() {
  echo "error: $*" >&2
  exit 1
}

parse_array() {
  local section="$1"
  local key="$2"
  local file="$3"

  awk -v section="$section" -v key="$key" '
    function trim(s) {
      sub(/^[[:space:]]+/, "", s)
      sub(/[[:space:]]+$/, "", s)
      return s
    }
    BEGIN {
      in_section = 0
      in_array = 0
    }
    /^\[/ {
      current = $0
      gsub(/^\[/, "", current)
      gsub(/\]$/, "", current)
      in_section = (current == section)
      in_array = 0
    }
    in_section && $0 ~ ("^" key "[[:space:]]*=") {
      in_array = 1
      next
    }
    in_section && in_array {
      line = trim($0)
      if (line == "]") {
        exit
      }
      gsub(/^[[:space:]]*"/, "", line)
      gsub(/",[[:space:]]*$/, "", line)
      gsub(/"$/, "", line)
      if (line != "") {
        print line
      }
    }
  ' "$file"
}

copy_preserving_path() {
  local src_rel="$1"
  local src_abs="$REPO_ROOT/$src_rel"
  local dest_abs="$TARGET_DIR/$src_rel"

  [[ -f "$src_abs" ]] || die "missing source file: $src_rel"

  mkdir -p "$(dirname "$dest_abs")"
  cp "$src_abs" "$dest_abs"
}

create_runtime_dirs() {
  mkdir -p \
    "$TARGET_DIR/ops/tickets" \
    "$TARGET_DIR/ops/handoffs" \
    "$TARGET_DIR/ops/qa" \
    "$TARGET_DIR/ops/templates"

  : > "$TARGET_DIR/ops/tickets/.gitkeep"
  : > "$TARGET_DIR/ops/handoffs/.gitkeep"
  : > "$TARGET_DIR/ops/qa/.gitkeep"
}

main() {
  [[ $# -eq 3 ]] || {
    usage
    exit 1
  }

  local command="$1"
  local preset_name="$2"
  TARGET_DIR="$3"

  [[ "$command" == "init" ]] || die "unsupported command: $command"
  [[ "$preset_name" == "website" ]] || die "unsupported preset: $preset_name"

 local preset_file="$REPO_ROOT/presets/$preset_name.toml"
  [[ -f "$preset_file" ]] || die "missing preset file: presets/$preset_name.toml"

  mkdir -p "$TARGET_DIR"

  local runtime_files=()
  local role_files=()
  local template_files=()
  local skill_files=()
  local path

  while IFS= read -r path; do
    runtime_files+=("$path")
  done < <(parse_array "runtime" "include" "$preset_file")

  while IFS= read -r path; do
    role_files+=("$path")
  done < <(parse_array "roles" "include" "$preset_file")

  while IFS= read -r path; do
    template_files+=("$path")
  done < <(parse_array "templates" "include" "$preset_file")

  while IFS= read -r path; do
    skill_files+=("$path")
  done < <(parse_array "skills" "include" "$preset_file")

  create_runtime_dirs

  for path in "${runtime_files[@]}"; do
    copy_preserving_path "$path"
  done

  for path in "${role_files[@]}"; do
    copy_preserving_path "$path"
  done

  for path in "${template_files[@]}"; do
    copy_preserving_path "$path"
  done

  for path in "${skill_files[@]}"; do
    copy_preserving_path "$path"
  done

  echo "Bootstrapped '$preset_name' preset into: $TARGET_DIR"
  echo "Invocation:"
  echo "  ./scripts/rensei-init.sh init website $TARGET_DIR"
}

main "$@"
