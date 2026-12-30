---
name: agent-evals-and-gates
description: Use before and after changing agent prompts, tools, edit matching, compaction, or routing to run deterministic evals, compare JSONL runs against a baseline, and block noisy claims.
---

Never ship behavioral changes to an AI harness on vibes alone.

## When to use

- After editing prompts, tool schemas, edit matchers, compaction, or model routing.
- When evaluating a new model provider, advisor tool, or MCP integration.
- Not for pure documentation or formatting edits that cannot alter model behavior.

## Workflow

1. **Pre-register the gate** using [templates/eval-gate.md](templates/eval-gate.md) before running the candidate.
2. **Hold invariants constant**:
   - Same task/edit suite, same grader/hidden tests, same model and effort/temperature settings unless the model *is* the variable under test.
3. **Measure more than pass rate**:
   - Track pass rate, edit-apply success, malformed tool call rate, tool calls per task, cache hit ratio, cost, and wall time.
4. **Compare runs with [scripts/compare_eval_runs.py](scripts/compare_eval_runs.py)**:
   ```sh
   python3 scripts/compare_eval_runs.py \
     --baseline runs/base.jsonl \
     --candidate runs/cand.jsonl
   ```
5. **Respect noise**:
   - Small suites (e.g., 12–20 tasks) cannot resolve 1–2% deltas; call a difference inside noise a **tie**.
   - Separate infrastructure errors (timeouts, rate limits) from model capability failures.

## Stop rules

- Stop if baseline and candidate ran on different task sets, graders, or prompt versions without disclosure.
- Stop if a regression on pass rate or malformed tool calls lacks a documented root cause.
- Stop claiming "improvement" when the delta is a single task flip on a small suite without checking repeatability.

## Handoff

- **Requires:** baseline and candidate JSONL eval logs (or a new task suite when none exists).
- **Produces:** filled `eval-gate.md` and `compare_eval_runs.py` delta summary.
- **Next:** `release-and-perf-discipline` to record the result in `EXPERIMENTS.md` / `STATUS.md`.
- **On failure:** keep the baseline, record the negative result, and isolate the regression.
