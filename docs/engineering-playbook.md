# Engineering Playbook

Language-agnostic workflow for combining SCARAB's skills and agents in any repository.

## Standard feature, fix, or AI change

1. **Frame the change** (`design-orthogonality-and-contracts`) — lock goal, non-goals, separated constants/config, contracts, API evolution, dependency hygiene, and patterns.
2. **Implement cleanly** (`software-engineer` or `ai-engineer` with `clean-code-and-readability` + `security-and-bounds`):
   - Keep functions cohesive, avoid AI slop, never hardcode secrets or magic constants, log safely with correlation IDs.
   - Run `check_complexity.py` and `scan_hazards.py` on modified files.
3. **Debug systematically when things break** (`debugging-and-root-cause`) — reproduce first, binary-search or `git bisect`, fix the cause rather than the symptom.
4. **Lock behavior** (`testing-and-refactoring`) — write deterministic tests covering happy paths, boundaries, and failure cases; review snapshot diffs by eye.
5. **If touching LLMs, prompts, tools, RAG, or compaction** — follow `prompt-and-tool-design` (structured outputs, prompt-injection trust boundaries) and `context-and-cost-engineering` (context budget, grounding, routing, fallbacks), then compare JSONL logs with `agent-evals-and-gates`.
6. **Review** (`code-reviewer` + `code-review-and-diff-hygiene`) — read-only review checking both Software Engineering and AI Engineering quality before opening or merging a PR.
7. **Verify and ship** (`release-and-perf-discipline`) — run formatter, strict linter, type checker, and test suite; profile before optimizing; record machine specs; sync living docs.

## Failure routing

| Symptom | Skill / Agent |
| --- | --- |
| Magic literals, duplicated config, breaking schema change, bloated deps | `design-orthogonality-and-contracts` |
| Long functions, useless comments, bloated wrappers | `clean-code-and-readability` / `software-engineer` |
| Plaintext API key, unbounded buffer, noisy/unsafe logs | `security-and-bounds` |
| Intermittent failure, regression, blind trial-and-error edits | `debugging-and-root-cause` |
| Flaky test or bulk-accepted snapshot | `testing-and-refactoring` |
| Malformed LLM output, prompt injection, cache misses | `prompt-and-tool-design` / `ai-engineer` |
| Context rot, ungrounded claims, runaway cost/latency | `context-and-cost-engineering` / `ai-engineer` |
| Unverified "faster/better" claim | `agent-evals-and-gates` or `release-and-perf-discipline` |
| Unfocused diff or missed defect before merge | `code-reviewer` / `code-review-and-diff-hygiene` |
