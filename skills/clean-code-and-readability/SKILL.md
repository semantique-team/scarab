---
name: clean-code-and-readability
description: Use when writing, editing, or refactoring source code to keep names crisp, functions cohesive, nesting shallow, error paths explicit, and diffs easy for humans to review.
---

Optimize code for the next reader, not for cleverness.

## When to use

- During implementation of any feature, fix, or refactor.
- When reviewing a file whose functions have grown long, deeply nested, or hard to scan.
- Not as an excuse for unrelated drive-by formatting across untouched files.

## Workflow

1. **Name for intent**:
   - Functions describe *what* they do (verb phrase); booleans read as predicates (`is_ready`, `has_pending`).
   - Avoid vague names (`data`, `item`, `helper`, `manager`, `handle_stuff`) and misleading abbreviations.
2. **Keep functions cohesive and shallow**:
   - One level of abstraction per function; extract a helper only when it names a real concept or removes real duplication.
   - Use early returns / guard clauses to flatten nesting past 3 levels.
3. **Separate commands from queries**:
   - Functions that mutate state should make mutation obvious; pure queries should not have hidden side effects.
4. **Keep error handling clean**:
   - Return structured errors with context; never swallow exceptions/errors or mix happy-path logic with recovery spaghetti.
   - Avoid returning `null`/`None` to mean both "not found" and "failed".
5. **Comments explain *why*, not *what***:
   - Delete comments that restate the next line.
   - Keep short comments explaining invariants, protocol quirks, or non-obvious trade-offs.
6. Run [scripts/check_complexity.py](scripts/check_complexity.py) on modified files to flag long functions, deep nesting, and suspicious error handling:
   ```sh
   python3 scripts/check_complexity.py path/to/file_or_dir
   ```
7. Use [references/clean-code-checklist.md](references/clean-code-checklist.md) for the full pre-commit pass.

## Stop rules

- Stop if extracting helpers creates trivial one-line indirections that hide the flow instead of clarifying it.
- Stop if a cleanup changes observable behavior without a test covering that change.
- Stop and split the commit if cleanup touches lines unrelated to the current task.

## Handoff

- **Requires:** clear task scope and contracts from `design-orthogonality-and-contracts`.
- **Produces:** readable, cohesive code with low nesting and clean error paths.
- **Next:** `testing-and-refactoring` and `code-review-and-diff-hygiene`.
- **On failure:** revert unnecessary abstraction and keep the simplest code that satisfies the contract.
