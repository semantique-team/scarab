# Engineering Playbook

How to combine SCARAB's skills and agents from initial design to merged PR.

## Standard feature or fix

1. **Frame the change** (`design-orthogonality-and-contracts`) — lock goal, non-goals, contracts, invariants, and reversibility.
2. **Implement cleanly** (`clean-code-and-readability`, `defensive-systems-and-concurrency`) — keep functions cohesive, bound every resource, and run `check_complexity.py` and `scan_hazards.py` on touched files.
3. **Lock behavior** (`testing-and-refactoring`) — write deterministic tests for the new or fixed behavior; review snapshot diffs by eye.
4. **If the change touches prompts, tools, compaction, or routing** — apply `prompt-and-tool-design`, then run `agent-evals-and-gates` (`compare_eval_runs.py`) against a baseline.
5. **Review** (`code-review-and-diff-hygiene`) — spawn read-only review agents in parallel:
   - `code-reviewer` for every non-trivial diff.
   - `systems-auditor` when touching async, locks, channels, subprocesses, or parsers.
   - `architecture-reviewer` when crossing module/crate boundaries.
   - `ai-engineer` when touching prompts, tool schemas, or context management.
   - `dragonfly-reviewer` for changes inside `semantique-team/dragonfly`.
6. **Verify and ship** (`release-and-perf-discipline`) — run full fmt/lint/test gates, record machine specs for any perf claim, update living docs, and open a PR from a feature branch.

## Failure routing

| Symptom | Go back to |
| --- | --- |
| Diff spills across unrelated modules | `design-orthogonality-and-contracts` |
| Long or deeply nested function | `clean-code-and-readability` / `refactor-coach` |
| Panic, lock-across-await, or unbounded buffer | `defensive-systems-and-concurrency` / `systems-auditor` |
| Flaky test or bulk-accepted snapshot | `testing-and-refactoring` |
| Repeated malformed tool calls or cache misses | `prompt-and-tool-design` / `ai-engineer` |
| Unverified "it feels faster/better" claim | `agent-evals-and-gates` or `release-and-perf-discipline` |
