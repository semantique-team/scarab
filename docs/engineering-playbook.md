# Engineering Playbook

Language-agnostic workflow for combining SCARAB's skills and agents in any repository.

## Standard feature, fix, or AI change

1. **Frame the change** (`design-orthogonality-and-contracts`) — lock goal, non-goals, separated constants/config, contracts, invariants, and reversibility.
2. **Implement cleanly** (`software-engineer` or `ai-engineer` with `clean-code-and-readability` + `security-and-bounds`):
   - Keep functions cohesive, avoid AI slop, never hardcode secrets or magic constants.
   - Run `check_complexity.py` and `scan_hazards.py` on modified files.
3. **Lock behavior** (`testing-and-refactoring`) — write deterministic tests covering happy paths, boundaries, and failure cases; review snapshot diffs by eye.
4. **If touching prompts, tools, models, retrieval, or compaction** — follow `prompt-and-tool-design` and compare baseline vs candidate JSONL logs with `agent-evals-and-gates` (`compare_eval_runs.py`).
5. **Review** (`code-reviewer` + `code-review-and-diff-hygiene`) — read-only review checking both Software Engineering and AI Engineering quality before opening or merging a PR.
6. **Verify and ship** (`release-and-perf-discipline`) — run formatter, strict linter, type checker, and test suite; record machine specs for any perf claim; sync living docs.

## Failure routing

| Symptom | Skill / Agent |
| --- | --- |
| Magic literals, duplicated config, or tangled modules | `design-orthogonality-and-contracts` |
| Long functions, useless comments, bloated wrappers | `clean-code-and-readability` / `software-engineer` |
| Plaintext API key, unbounded buffer, missing timeout | `security-and-bounds` |
| Flaky test or bulk-accepted snapshot | `testing-and-refactoring` |
| Repeated malformed tool calls, cache misses, context blowup | `prompt-and-tool-design` / `ai-engineer` |
| Unverified "faster/better" claim | `agent-evals-and-gates` or `release-and-perf-discipline` |
| Unfocused diff or missed defect before merge | `code-reviewer` / `code-review-and-diff-hygiene` |
