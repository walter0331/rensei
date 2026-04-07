# Paperclip Role Metadata

## Purpose

This document explains the structured role metadata source for the Paperclip adapter layer.

## Source Of Truth

The adapter-specific role metadata now lives in:

- `adapters/paperclip/roles/pm.json`
- `adapters/paperclip/roles/platform-engineer.json`
- `adapters/paperclip/roles/qa.json`

These files are adapter inputs.
They do not replace the authored role contracts in `agents/`.

## Why This Exists

The previous adapter metadata model split each role across multiple shell case statements.

The structured metadata files solve that by keeping each role's adapter-level data in one place:
- display name
- capabilities
- reasoning/search defaults
- runtime timeouts
- budgets
- reporting relationship
- permissions

## Boundary Rule

Role identity and operating contract remain authored in:
- `agents/<role>/AGENTS.md`
- `agents/<role>/SOUL.md`

Paperclip adapter metadata remains authored in:
- `adapters/paperclip/roles/*.json`

Generated runtime-facing artifacts remain output only:
- `adapters/paperclip/generated/**`
