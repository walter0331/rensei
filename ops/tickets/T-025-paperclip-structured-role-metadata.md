# T-025 Paperclip Structured Role Metadata

## Owner
PM

## Assignee
platform-engineer

## Goal
Replace fragmented Paperclip role metadata logic with a structured metadata source that is easier to extend and review.

## Scope
- Included: add structured role metadata files
- Included: document the adapter metadata boundary
- Excluded: changing authored role truth in `agents/`

## Acceptance Criteria
1. The repo contains structured role metadata files for PM, platform-engineer, and QA.
2. The new metadata keeps each role's adapter defaults in one place.
3. The adapter metadata boundary is documented.
4. Authored role contracts remain in `agents/`.
5. QA can verify the result by file inspection.

## Status
closed
