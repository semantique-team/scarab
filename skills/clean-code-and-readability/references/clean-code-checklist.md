# Clean Code & Anti-AI-Slop Checklist

## Separation of Constants & Config
- Magic numbers, timeouts, retry counts, size caps, and URLs live in named constants or config modules with units (`TIMEOUT_MS`, `MAX_BYTES`).
- Domain strings and protocol keys are not duplicated verbatim across files.
- Environment-specific defaults are centralized, never buried inside conditionals.

## Names & Functions
- Every symbol reveals intent without needing a comment.
- Functions fit roughly in one screen (~50–80 lines) and take short parameter lists (group related options into a struct/object).
- No boolean flag parameters switching a function between two unrelated behaviors.

## Control Flow & Errors
- Guard clauses used for invalid/empty inputs; nesting depth ≤ 3–4.
- Exhaustive match/switch over enums/unions instead of brittle string checks.
- Errors propagate with context; zero silent `catch {}`, bare `except:`, or hidden default returns.

## Anti-AI-Slop
- No comments that restate the next line — explain *why* (invariants, trade-offs, quirks) only.
- No speculative abstractions, single-use wrappers, or "enterprise" factory layers for a simple function.
- No dead code, commented-out blocks, or unused imports/flags.
- No filler prose, agreeable boilerplate, or vague error messages ("Something went wrong").
- No copy-pasted boilerplate when a small shared helper already exists.
