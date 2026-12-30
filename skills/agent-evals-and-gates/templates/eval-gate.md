# Eval Gate

- **ID:** `E-XXX`
- **Hypothesis:** What changed and why it should help (or not hurt).
- **Suite:** Path and count of tasks/cases (e.g., `eval/edit` 14 cases, `eval/tasks` 12 tasks).
- **Invariants:** Model, provider, temperature/effort, grader version.
- **Pass criteria (fixed before run):**
  - Primary metric: e.g. pass rate ≥ baseline.
  - Guardrails: malformed tool calls ≤ baseline, cost/wall-time within budget.
- **Result:** `PASS` | `TIE` | `FAIL` (record exact counts and deltas).
- **Notes / negative findings:** Any failures, infra errors, or follow-ups.
