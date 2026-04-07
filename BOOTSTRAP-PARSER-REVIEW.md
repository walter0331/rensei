# Bootstrap Parser Review

## Decision

Keep the current shell-based preset parser for now, but treat it as intentionally limited infrastructure.

## Why Keep It For Now

- it currently supports the subset of preset syntax this repo actually uses
- the highest-value maintainability problems are in the Paperclip adapter layer, not in bootstrap parsing
- changing bootstrap parsing now would widen the refactor scope without solving the main adapter risk

## Known Limits

The current parser in `scripts/rensei-init.sh` is only suitable for the current preset style:
- section headers
- string-array includes
- simple line-oriented parsing

It should not be treated as a general TOML parser.

## Follow-Up Rule

If presets grow beyond the current subset, replace or isolate the parser before adding more complexity to bootstrap behavior.
