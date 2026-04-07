# T-026 Paperclip Safe Serialization Refactor

## Owner
PM

## Assignee
platform-engineer

## Goal
Move Paperclip generation logic to safer standalone Python modules so JSON output is built through structured serialization instead of manual shell assembly.

## Scope
- Included: standalone Python generation/apply modules
- Included: preserve current shell entrypoints
- Excluded: output format changes

## Acceptance Criteria
1. The repo contains standalone Python modules for bundle, org seed, provisioning, apply, and workflow sync generation.
2. Existing shell entrypoints delegate to the new Python modules.
3. Generated outputs remain available under the current paths.
4. Manual JSON assembly is removed from the main adapter generation path.
5. QA can verify the result by file inspection and one local generation run.

## Status
closed
