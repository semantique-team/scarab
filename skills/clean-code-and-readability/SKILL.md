---
name: clean-code-and-readability
description: Use when writing, editing, or refactoring code in any language to keep names crisp, constants separated, functions cohesive, nesting shallow, and code free of AI slop.
---

Optimize code for the next reader — concise, honest, and free of bloat or AI slop.

## When to use

- During implementation of any feature, fix, or refactor in any language.
- When reviewing code that has long functions, magic literals, deep nesting, or bloated abstractions.
- Not as an excuse for unrelated drive-by formatting across untouched files.

## Workflow

1. **Name for intent & separate constants**:
   - Functions describe *what* they do (verb phrase); booleans read as predicates (`is_ready`, `has_pending`).
   - Extract magic numbers, timeouts, limits, and repeated strings into named constants with units.
2. **Keep functions cohesive and shallow**:
   - One level of abstraction per function; extract a helper only when it names a real concept or removes real duplication.
   - Use early returns / guard clauses to flatten nesting past 3 levels.
3. **Strip AI slop** (see [references/clean-code-checklist.md](references/clean-code-checklist.md)):
   - Delete comments that restate the next line (`// increment counter`).
   - Reject single-use wrapper classes/helpers, speculative "future-proof" config flags, and vague placeholder names (`data`, `result`, `helper`, `manager`).
   - Never add silent fallback values (`return None`, `return []`, `catch {}`) that disguise broken assumptions.
4. **Separate commands from queries & keep errors clean**:
   - Mutations should be obvious; pure queries should not hide side effects.
   - Propagate errors with context; never swallow exceptions or discard fallible results.
5. Run [scripts/check_complexity.py](scripts/check_complexity.py) on modified files:
   ```sh
   python3 scripts/check_complexity.py path/to/file_or_dir
   ```

## Stop rules

- Stop if extracting helpers creates trivial one-line indirections that obscure control flow.
- Stop if a cleanup changes observable behavior without a test covering that change.
- Stop and split the commit if cleanup touches lines unrelated to the current task.

## Handoff

- **Requires:** clear task scope and contracts from `design-orthogonality-and-contracts`.
- **Produces:** readable, cohesive, slop-free code with separated constants and clean error paths.
- **Next:** `security-and-bounds` and `testing-and-refactoring`.
- **On failure:** revert unnecessary abstraction and keep the simplest code that satisfies the contract.
