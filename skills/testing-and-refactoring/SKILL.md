---
name: testing-and-refactoring
description: Use when fixing bugs, adding tests, or refactoring existing code to protect behavior with deterministic tests, review snapshots carefully, and keep edits small and reversible.
---

Lock behavior with fast deterministic tests before changing structure.

## When to use

- For every bug fix (write a failing regression test first when feasible).
- Before refactoring legacy or tightly coupled code.
- When updating snapshot tests or test fixtures.

## Workflow

1. **Choose the right test seam**:
   - Prefer fast unit/integration tests over brittle end-to-end tests that depend on external networks.
   - Use deterministic fakes (e.g., scripted HTTP/SSE servers, temp dirs, fixed clocks/seeds) instead of flaky sleeps.
2. **Test behavior and edge cases, not implementation details**:
   - Cover empty input, boundary limits, malformed input, error paths, and cancellation/timeout paths.
   - Name tests after the invariant being verified (`rejects_unbounded_payload`, not `test_case_3`).
3. **Refactor in small green steps**:
   - Add characterization tests before altering untested code.
   - Separate structural refactors from behavior changes (different commits when practical).
4. **Review snapshots by eye**:
   - Inspect every changed snapshot line; never bulk-accept snapshot updates without confirming each diff is intentional.
5. See [references/refactoring-catalog.md](references/refactoring-catalog.md) for safe moves.

## Stop rules

- Stop if a test passes only because of a generous `sleep` or retry loop — make synchronization deterministic.
- Stop if a refactor requires deleting existing assertions without replacing them with stronger behavioral checks.
- Stop if a snapshot change alters unrelated screens or outputs.

## Handoff

- **Requires:** changed behavior or target code seam.
- **Produces:** passing deterministic tests and minimal refactor diff.
- **Next:** `code-review-and-diff-hygiene`.
- **On failure:** revert the refactor step, restore green tests, and take a smaller step.
