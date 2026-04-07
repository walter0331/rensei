# T-028 Paperclip Validation Boundary

## Owner
PM

## Assignee
platform-engineer

## Goal
Add explicit validation for adapter role metadata and generated artifacts.

## Scope
- Included: validation command and validation module
- Included: checks for role metadata and generated outputs
- Excluded: full JSON Schema system

## Acceptance Criteria
1. The repo contains a validation command for the Paperclip adapter layer.
2. Validation checks required role metadata fields.
3. Validation checks expected generated artifacts.
4. Validation can run locally without a live Paperclip instance.
5. QA can verify the result by one local validation command.

## Status
closed
