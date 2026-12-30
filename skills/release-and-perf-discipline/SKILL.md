---
name: release-and-perf-discipline
description: Use before committing, opening a PR, or claiming a performance improvement to run full quality gates, record machine specs and benchmark numbers, and keep status/design docs aligned.
---

Ship only what is measured, verified, and truthfully documented.

## When to use

- Before finalizing a PR, release, or milestone.
- Whenever claiming a startup, memory, binary-size, latency, or throughput change.
- Not for quick mid-branch WIP experiments labeled as drafts.

## Workflow

1. **Run the repo's full gate suite** (for Rust repos like Dragonfly):
   ```sh
   cargo fmt --all -- --check
   cargo clippy --all-targets -- -D warnings
   cargo test
   ```
2. **Record real measurements for performance claims**:
   - State exact machine specs (OS, CPU, RAM, build profile/commit).
   - Compare against pre-declared gates (e.g., `EXPERIMENTS.md`); call differences inside noise a **tie**.
3. **Verify the real artifact**:
   - Smoke-test the built binary or rendered screen, not only unit tests.
   - Review snapshot diffs by eye before committing.
4. **Sync living docs**:
   - Update `STATUS.md`, design docs (`docs/design.md`), and `CHANGELOG.md` whenever behavior, architecture, or decisions change.
   - Never leave stale "next step" items or contradictory design notes behind.
5. See [references/release-checklist.md](references/release-checklist.md) for the final sign-off checklist.

## Stop rules

- Stop if any formatter, strict lint, or test fails — do not bypass or suppress warnings without justification.
- Stop claiming a speedup or size reduction without before/after numbers on the same machine.
- Stop pushing directly to `main` — always open a feature branch and submit a PR.

## Handoff

- **Requires:** clean reviewed diff from `code-review-and-diff-hygiene` and eval results if behavior changed.
- **Produces:** verified commit/PR, updated docs, and recorded benchmark/eval numbers.
- **Next:** merge via PR and verify CI passes across target platforms.
- **On failure:** fix the failing gate or revert the unverified optimization before merging.
