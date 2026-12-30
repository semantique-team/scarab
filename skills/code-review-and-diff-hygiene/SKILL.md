---
name: code-review-and-diff-hygiene
description: Use when reviewing a git diff, PR, or commit sequence in any repo to catch bugs, plaintext secrets, hardcoded constants, AI slop, AI-engineering flaws, and missing tests without nitpicking.
---

Find real defects first, explain *why* they matter, and propose the smallest concrete fix.

## When to use

- Before opening a PR or merging a feature branch in any repository.
- When running a peer review or subagent review on changed files.
- When splitting a large working tree into clean logical commits.

## Workflow

1. **Read the full diff and scope**:
   - Inspect `git diff` / `git status` and compare against the task goal and repo rules (`AGENTS.md`).
   - Check that unrelated files, debug prints, or stray edits did not sneak in.
2. **Review in priority order** (see [references/review-rubric.md](references/review-rubric.md)):
   1. Correctness & security (silent bugs, **plaintext API keys/secrets**, injection, broken invariants).
   2. Bounds & reliability (unbounded buffers/queues, missing timeouts, panics, lock hazards).
   3. Architecture & Clean Code (hardcoded constants, DRY violations, coupling, deep nesting, dead code).
   4. Anti-AI-slop (single-use wrappers, useless comments, fake fallbacks, bloated abstractions).
   5. AI engineering quality (prompt cache stability, strict tool schemas, output caps, eval gates).
   6. Tests & commit hygiene (missing regression test, flaky timing, unreviewed snapshots).
3. **Report using [templates/review-report.md](templates/review-report.md)**:
   - Tag every finding `CRITICAL`, `MAJOR`, `MINOR`, or `NIT`, with exact `file:line`.
   - Give a concrete fix direction — never vague complaints ("consider refactoring").
4. **Verify commit hygiene**:
   - One logical change per commit; conventional commit prefix (`feat(scope): …`, `fix(scope): …`, `docs: …`).
   - Never merge when any `CRITICAL` finding remains open.

## Stop rules

- Stop if the diff is too large to review coherently — ask to split it into logical commits first.
- Stop and block merge if any `CRITICAL` finding (correctness bug, plaintext secret, data loss, panic path, security flaw) is unresolved.
- Stop manufacturing `NIT` findings when the diff is clean; explicitly approve clean code.

## Handoff

- **Requires:** git diff, task description, and repository rules (`AGENTS.md`).
- **Produces:** severity-ranked review report with verdict (`APPROVE` | `APPROVE_WITH_NITS` | `CHANGES_REQUESTED`).
- **Next:** fix findings, re-verify checks, then proceed to `release-and-perf-discipline`.
- **On failure:** return to the owning module and add a regression test for each confirmed bug.
