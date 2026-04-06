#!/usr/bin/env bash

description_from_agents() {
  awk '
    /^## Mission/ { flag=1; next }
    flag && /^(---|##)/ { exit }
    flag && /[[:alpha:]]/ { printf "%s ", $0 }
  ' "$1" | sed 's/  */ /g; s/ $//'
}

json_escape() {
  printf '%s' "$1" | sed \
    -e 's/\\/\\\\/g' \
    -e 's/"/\\"/g'
}

title_for_role() {
  case "$1" in
    pm) echo "Project Manager" ;;
    platform-engineer) echo "AI Platform Engineer" ;;
    qa) echo "QA Agent" ;;
    *) echo "$1" ;;
  esac
}

display_name_for_role() {
  case "$1" in
    pm) echo "Rensai Project Manager" ;;
    platform-engineer) echo "Rensai AI Platform Engineer" ;;
    qa) echo "Rensai QA Agent" ;;
    *) echo "Rensai $1" ;;
  esac
}

capabilities_for_role() {
  case "$1" in
    pm) echo "Break goals into tickets, coordinate engineer and QA flow, gate completion on QA sign-off" ;;
    platform-engineer) echo "Implement scoped tickets, define interface contracts, hand off test surface to QA" ;;
    qa) echo "Verify acceptance criteria, test interface contracts, return sign-off or rejection to PM" ;;
    *) echo "Execute assigned work in the Rensai agent system" ;;
  esac
}

reasoning_for_role() {
  case "$1" in
    pm) echo "medium" ;;
    platform-engineer) echo "high" ;;
    qa) echo "medium" ;;
    *) echo "medium" ;;
  esac
}

search_for_role() {
  case "$1" in
    pm) echo "true" ;;
    platform-engineer) echo "true" ;;
    qa) echo "false" ;;
    *) echo "false" ;;
  esac
}

timeout_for_role() {
  case "$1" in
    pm) echo "900" ;;
    platform-engineer) echo "1200" ;;
    qa) echo "900" ;;
    *) echo "900" ;;
  esac
}

budget_for_role() {
  case "$1" in
    pm) echo "2500" ;;
    platform-engineer) echo "5000" ;;
    qa) echo "2500" ;;
    *) echo "2500" ;;
  esac
}

reports_to_ref_for_role() {
  case "$1" in
    pm) echo "null" ;;
    platform-engineer) echo "pm" ;;
    qa) echo "pm" ;;
    *) echo "pm" ;;
  esac
}

runtime_loop_for_role() {
  case "$1" in
    pm) echo "Review assigned goals, break them into tickets, route work to engineer and QA, and close work only after QA sign-off." ;;
    platform-engineer) echo "Check assigned implementation work, build scoped changes, document the interface contract, and hand the test surface to QA." ;;
    qa) echo "Check assigned verification work, test acceptance criteria and contract behavior, and return sign-off or rejection to PM." ;;
    *) echo "Review assigned work and execute within the team contract." ;;
  esac
}

icon_for_role() {
  case "$1" in
    pm) echo "📋" ;;
    platform-engineer) echo "🛠️" ;;
    qa) echo "✅" ;;
    *) echo "🤖" ;;
  esac
}

permissions_for_role() {
  case "$1" in
    pm) echo '{"canHireDirect":false,"canSetSubordinateBudgets":true,"canAccessCompanySecrets":false}' ;;
    platform-engineer) echo '{"canHireDirect":false,"canSetSubordinateBudgets":false,"canAccessCompanySecrets":false}' ;;
    qa) echo '{"canHireDirect":false,"canSetSubordinateBudgets":false,"canAccessCompanySecrets":false}' ;;
    *) echo '{"canHireDirect":false,"canSetSubordinateBudgets":false,"canAccessCompanySecrets":false}' ;;
  esac
}
