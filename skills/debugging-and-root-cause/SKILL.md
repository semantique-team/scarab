---
name: debugging-and-root-cause
description: Use when diagnosing a bug, failing test, regression, or unexpected behavior in any language to reproduce first, isolate the root cause systematically, avoid blind fixes, and lock the fix with a regression test.
---

Never guess at a fix — prove the cause first.

## When to use

- When a test fails, a crash occurs, or runtime behavior disagrees with expectations.
- When tracking down a regression across recent commits.
- Not for speculative refactors unrelated to a concrete failure.

## Workflow

1. **Reproduce reliably first**:
   - Capture the exact command, input, error message, and environment.
   - Shrink the reproducer to the smallest case that still fails.
2. **Separate symptom from root cause**:
   - Read the full error/stack trace before changing code.
   - Check assumptions one at a time using targeted logs, assertions, or debugger inspection — never random edits.
3. **Binary-search the fault**:
   - Narrow the failing code path by halves (comment/isolate stages or check intermediate values).
   - For regressions across git history, use `git bisect` to pinpoint the exact introducing commit.
4. **Apply the smallest root-cause fix**:
   - Fix the violated invariant at its source, not with a band-aid check downstream.
   - Avoid mixing unrelated cleanups into the bug-fix diff.
5. **Lock it with a regression test**:
   - Write a deterministic test that fails before the fix and passes after.
   - Re-run the relevant test suite and remove temporary debug prints.

## Stop rules

- Stop if you have tried two speculative fixes without a hypothesis supported by evidence — step back and instrument properly.
- Stop if a fix silences the error (empty catch, fallback default, relaxed assertion) instead of fixing the cause.
- Stop if you cannot explain *why* the bug happened before proposing the patch.

## Handoff

- **Requires:** failing command, logs/error output, or reproduction steps.
- **Produces:** confirmed root cause, minimal fix, and regression test.
- **Next:** `code-review-and-diff-hygiene`.
- **On failure:** escalate with the exact minimal reproducer, ruled-out hypotheses, and next experiment.
