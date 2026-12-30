# Release & Performance Checklist

## Quality Gates
- Formatting clean (`cargo fmt --all -- --check`, `ruff format --check`, or equivalent).
- Strict lints clean (`cargo clippy --all-targets -- -D warnings`).
- Full relevant test suite green, with snapshot diffs reviewed by eye.
- No stray debug logs, temp files, or uncommitted generated artifacts.

## Performance Claims
- Exact commit hash, build mode (`--release`), OS, CPU, and RAM recorded.
- Median/p95/sample count reported (never a single lucky timing).
- Gates fixed *before* running the measurement.
- Difference inside measurement noise is reported honestly as a tie.

## Docs & Git Hygiene
- One logical change per commit; conventional commit messages.
- Feature branch → PR (never direct push to `main`).
- `STATUS.md`, design doc, and `CHANGELOG.md` updated to match reality.
