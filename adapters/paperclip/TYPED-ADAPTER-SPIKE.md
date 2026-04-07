# Typed Adapter Spike

## Decision

Use a Python-first typed refactor path for the current `adapters/paperclip/` layer.

## Why Python First

Python is the best fit for the next refactor step because:
- it is already available in the current environment
- parts of the current adapter logic already rely on Python
- it gives immediate safer serialization and structured data handling
- it avoids introducing a new Node or TypeScript toolchain before the team has validated the adapter model

## Why Not TypeScript First

TypeScript remains a credible future direction, but not the best immediate refactor path because:
- it would add a fresh toolchain decision on top of an already active adapter refactor
- the current repo does not yet need npm package management to solve the most urgent issues
- the highest-value fixes are data modeling, serialization, and orchestration clarity, all of which Python can address now

## Recommendation

Near-term:
- keep shell entrypoints stable
- move generation and validation logic into standalone Python files
- introduce structured role metadata files

Medium-term:
- re-evaluate TypeScript later if:
  - adapter surface grows significantly
  - shared runtime types become more important than local execution simplicity
  - a broader typed toolchain is adopted elsewhere in the repo

## Migration Shape

1. structured role metadata
2. standalone Python generation and validation modules
3. offline orchestrator entrypoint
4. validation boundary
5. later review whether a TypeScript migration still adds enough value
