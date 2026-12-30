---
name: code-review-and-diff-hygiene
description: Use when reviewing a git diff, PR, or commit sequence to deliver severity-ranked findings, concrete fixes, and clean single-purpose commit hygiene without nitpicking or scope creep.
---

Find real defects first, explain *why* they matter, and propose the smallest concrete fix.

## When to use

- Before opening a PR or merging a feature branch.
- When running a peer review or subagent review on changed files.
- When splitting a large working tree into clean logical commits.

## Workflow

1. **Read the full diff and scope**:
   - Inspect `git diff` / `git status` and compare against the task goal and repo rules (`AGENTS.md`).
   - Check that unrelated files, debug prints, or stray edits did not sneak in.
2. **Review in priority order** (see [references/review-rubric.md](references/review-rubric.md)):
   1. Correctness & edge cases (silent bugs, off-by-one, broken invariants).
   2. Security, bounds & concurrency (injection, unbounded buffers, locks across `.await`, panics).
   3. Design & orthogonality (coupling, leaky abstractions, unnecessary complexity).
   4. Tests & evals (missing regression test, flaky timing, unreviewed snapshot change).
   5. Readability & naming (misleading names, deep nesting, dead code).
3. **Report using [templates/review-report.md](templates/review-report.md)**:
   - Tag every finding with `CRITICAL`, `MAJOR`, `MINOR`, or `NIT`, plus exact `file:line`.
   - Include a concrete fix direction; do not write vague complaints ("consider refactoring").
4. **Verify commit hygiene**:
   - One logical change per commit; conventional commit prefix (`feat(scope): …`, `fix(scope): …`, `docs: …`, `bench: …`).
   - Never merge when any `CRITICAL` finding remains open.

## Stop rules

- Stop if the diff is too large to review coherently — ask to split it into logical commits first.
- Stop and block merge if any `CRITICAL` finding (correctness bug, data loss, panic path, security flaw) is unresolved.
- Stop manufacturing `NIT` findings when the diff is clean; explicitly approve clean code.

## Handoff

- **Requires:** git diff, task description, and repository rules (`AGENTS.md`).
- **Produces:** severity-ranked review report with verdict (`APPROVE` | `APPROVE_WITH_NITS` | `CHANGES_REQUESTED`).
- **Next:** fix findings, re-verify checks, then proceed to `release-and-perf-discipline`.
- **On failure:** return to the owning module and add a regression test for each confirmed bug.
