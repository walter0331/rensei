# T-013 Bootstrap Layer Normalization

## Owner
PM

## Assignee
platform-engineer

## Goal
Normalize bootstrap-layer ownership so presets and bootstrap scripts are clearly separated from reusable core assets in code and documentation.

## Scope
- Included: clarify or refactor bootstrap-layer ownership around `presets/` and bootstrap scripts
- Included: keep preset selection logic and bootstrap copy logic aligned with the architecture and migration plan
- Included: preserve current website bootstrap behavior
- Excluded: moving reusable core assets into their final future layout
- Excluded: implementing the Paperclip adapter

## Context Package
- `ARCHITECTURE.md`
- `MIGRATION-PLAN.md`
- `presets/website.toml`
- `scripts/rensei-init.sh`
- Constraint: behavior should remain stable while ownership becomes clearer

## Acceptance Criteria
1. The repo reflects a clearer bootstrap-layer ownership model in code, documentation, or layout.
2. Preset-driven bootstrap behavior remains working for the current `website` preset.
3. The change does not copy or depend on `ops/` history as reusable input.
4. The change does not pull Paperclip-specific behavior into the bootstrap layer yet.
5. QA can verify the change by file inspection and one documented local bootstrap path.

## Definition Of Done
- Bootstrap-layer ownership is clearer than before and consistent with the architecture
- Current `website` bootstrap behavior still works
- The ticket is ready for QA once the changed bootstrap path and ownership model are documented

## Status
closed

## Notes
- Assumptions: this ticket should improve bootstrap clarity without attempting the full core extraction.
- Escalations: if normalization requires the physical core boundary first, narrow the implementation and return the blocked part to PM.
- Engineer handoff created at `ops/handoffs/T-013-bootstrap-layer-normalization.md`.
- QA sign-off recorded at `ops/qa/T-013-bootstrap-layer-normalization.md`.
