---
name: release-and-perf-discipline
description: Use before committing, opening a PR, or claiming a performance improvement in any repo to run quality gates, profile before optimizing, record machine specs and benchmarks, and keep docs aligned.
---

Ship only what is measured, verified, and truthfully documented.

## When to use

- Before finalizing a PR, release, or milestone in any repository.
- Whenever claiming a startup, memory, bundle-size, latency, or throughput change.
- Not for quick mid-branch WIP experiments labeled as drafts.

## Workflow

1. **Run the repository's full gate suite** (formatter, strict linter, type checker, tests) and fix every reported error — e.g., `cargo fmt/clippy/test`, `ruff/mypy/pytest`, or `eslint/tsc/vitest`.
2. **Profile before optimizing**:
   - Follow [references/performance-pragmatics.md](references/performance-pragmatics.md) (avoid N+1 queries, hot-loop allocations, serial independent I/O, and unbounded caches).
   - State exact machine specs (OS, CPU, RAM, build profile/commit); call differences inside noise a **tie**.
3. **Verify the real artifact**:
   - Smoke-test the built binary, CLI, API, or rendered screen — not only unit tests.
   - Review snapshot diffs by eye before committing.
4. **Sync living docs**:
   - Update `STATUS.md`, design docs, README, and `CHANGELOG.md` whenever behavior, architecture, or decisions change.
   - Confirm no plaintext secrets or temporary files are staged (`git diff --cached`).
5. See [references/release-checklist.md](references/release-checklist.md) for the final sign-off checklist.

## Stop rules

- Stop if any formatter, strict lint, or test fails — do not bypass or suppress warnings without justification.
- Stop claiming a speedup or size reduction without before/after numbers on the same machine.
- Stop pushing directly to the default branch when the repo requires feature branches and PRs.

## Handoff

- **Requires:** clean reviewed diff from `code-review-and-diff-hygiene` and eval results if AI behavior changed.
- **Produces:** verified commit/PR, updated docs, and recorded benchmark/eval numbers.
- **Next:** merge via PR and verify CI passes across target platforms.
- **On failure:** fix the failing gate or revert the unverified optimization before merging.
