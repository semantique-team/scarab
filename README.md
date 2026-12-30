# SCARAB

> Open-source **Software & AI Engineering** skills and code-review agents grounded in *The Pragmatic Programmer*, *Clean Code*, and harness engineering — built for **[Dragonfly](https://github.com/semantique-team/dragonfly)** and compatible with **Claude Code**, **OpenCode**, **Antigravity**, and **Codex**.

Zero third-party runtime dependencies: every helper script uses Python 3.10+ stdlib only, and `install.sh` uses POSIX `sh`.

- **Organization:** [Semantique](https://github.com/semantique-team)
- **Sister repo (small local AI models):** [mantis](https://github.com/semantique-team/mantis)
- **License:** [Apache-2.0](LICENSE)
- **Playbook:** [docs/engineering-playbook.md](docs/engineering-playbook.md)
- **Dragonfly guide:** [docs/dragonfly-guide.md](docs/dragonfly-guide.md)
- **Changelog:** [CHANGELOG.md](CHANGELOG.md)

---

## Why SCARAB

MANTIS gives coding agents discipline for small local ML models. SCARAB gives them discipline for **building software and AI harnesses** — starting with **Dragonfly**:

- **Tangled changes & leaky abstractions** instead of orthogonal modules with explicit contracts.
- **Unreadable, deeply nested code** and silent error swallowing instead of clean, cohesive functions.
- **Unbounded queues, panics, and locks across `.await`** in async and systems code.
- **Vibe-based prompt and tool changes** shipped without bounded output contracts, cache stability, or eval runs.
- **Shallow code reviews** full of vague style nits instead of severity-ranked findings grounded in real failure modes.

---

## Engineering Flow

```text
0. design-orthogonality-and-contracts -> design brief (scope, contracts, invariants, reversibility)
1. clean-code-and-readability         -> cohesive code, shallow nesting, check_complexity.py
2. defensive-systems-and-concurrency  -> bounded resources, no unwrap/lock-await, scan_hazards.py
3. testing-and-refactoring            -> deterministic tests, safe refactors, snapshot review
4. code-review-and-diff-hygiene       -> severity-ranked review report, clean commits
   ── AI / harness track ──
5. prompt-and-tool-design             -> stable cache prefix, strict schemas, output caps
6. agent-evals-and-gates              -> pre-registered eval gate, compare_eval_runs.py
   ── sign-off ──
7. release-and-perf-discipline         -> fmt/clippy/test, machine-recorded benches, doc sync
```

See [docs/engineering-playbook.md](docs/engineering-playbook.md) for the full workflow and [docs/dragonfly-guide.md](docs/dragonfly-guide.md) for Dragonfly-specific usage.

---

## Skills Roster

| Stage | Skill | Track | Script (stdlib) | Purpose |
| --- | --- | --- | --- | --- |
| 0 | `design-orthogonality-and-contracts` | Software | — | Lock scope, module boundaries, DRY, Design by Contract, invariants, and reversibility before coding. |
| 1 | `clean-code-and-readability` | Software | `scripts/check_complexity.py` | Keep names crisp, functions cohesive, nesting shallow, and error paths explicit. |
| 2 | `defensive-systems-and-concurrency` | Software | `scripts/scan_hazards.py` | Bound queues/buffers/caches, prevent locks across `.await`, and remove panics outside tests. |
| 3 | `testing-and-refactoring` | Software | — | Protect behavior with deterministic tests, small green refactors, and eye-reviewed snapshots. |
| 4 | `code-review-and-diff-hygiene` | Software | — | Deliver severity-ranked findings with concrete fixes and clean single-purpose commits. |
| 5 | `prompt-and-tool-design` | AI Eng | — | Design minimal cache-friendly prompts, strict tool schemas, output caps, and actionable errors. |
| 6 | `agent-evals-and-gates` | AI Eng | `scripts/compare_eval_runs.py` | Pre-register eval gates, compare JSONL runs against baselines, and avoid small-suite noise traps. |
| 7 | `release-and-perf-discipline` | Release | — | Run full quality gates, record machine specs for perf claims, and sync living docs. |

Each skill is self-contained: copying a single `skills/<skill-id>/` directory into another repository leaves its instructions, references, templates, and script fully functional.

---

## Agents Roster

Custom subagents follow the markdown + YAML frontmatter format understood by **Dragonfly**, **Claude Code**, and **OpenCode**.

| Agent | Mode | Tools | Purpose |
| --- | --- | --- | --- |
| `code-reviewer` | Read-only | `Read, Grep, Glob, Bash` | Senior reviewer applying *Clean Code*, *Pragmatic Programmer*, correctness, and test checks. |
| `architecture-reviewer` | Read-only | `Read, Grep, Glob` | Audits orthogonality, DRY, contracts, reversibility, YAGNI, and design-doc drift. |
| `systems-auditor` | Read-only | `Read, Grep, Glob, Bash` | Audits Rust/systems safety: panics, locks across `.await`, bounds, timeouts, and cancellation. |
| `ai-engineer` | Read-only | `Read, Grep, Glob, Bash` | Audits prompts, tool schemas, output caps, compaction, cache stability, and eval coverage. |
| `refactor-coach` | Mutating | `Read, Grep, Glob, Edit, Write, Bash` | Performs minimal, behavior-preserving *Clean Code* refactors backed by tests. |
| `dragonfly-reviewer` | Read-only | `Read, Grep, Glob, Bash` | Dedicated reviewer enforcing Dragonfly `AGENTS.md`, crate boundaries, Semantique style, and gates. |

---

## Install

Clone SCARAB and run `install.sh` from your target repository (for `--scope project`) or anywhere (for `--scope global`):

```sh
git clone https://github.com/semantique-team/scarab.git
cd /path/to/dragonfly

# Preview first (no files touched)
/path/to/scarab/install.sh --target dragonfly --dry-run

# Install both skills (.agents/skills/) and agents (.dragonfly/agents/) into Dragonfly
/path/to/scarab/install.sh --target dragonfly

# Other clients
/path/to/scarab/install.sh --target opencode
/path/to/scarab/install.sh --target claude
/path/to/scarab/install.sh --target antigravity     # skills only
/path/to/scarab/install.sh --target codex           # skills only
/path/to/scarab/install.sh --target all             # deduplicated

# Global install, copy mode, or single skill/agent
/path/to/scarab/install.sh --target dragonfly --scope global
/path/to/scarab/install.sh --target dragonfly --mode copy --skill clean-code-and-readability
/path/to/scarab/install.sh --target dragonfly --mode copy --agent dragonfly-reviewer
```

Default destination paths:

| Client | Skills (project / global) | Agents (project / global) |
| --- | --- | --- |
| Dragonfly | `.agents/skills` / `~/.agents/skills` | `.dragonfly/agents` / `~/.config/dragonfly/agents` |
| OpenCode | `.opencode/skills` / `~/.config/opencode/skills` | `.opencode/agents` / `~/.config/opencode/agents` |
| Claude Code | `.claude/skills` / `~/.claude/skills` | `.claude/agents` / `~/.claude/agents` |
| Antigravity | `.agents/skills` / `~/.gemini/config/skills` | *(skills only)* |
| Codex | `.agents/skills` / `~/.agents/skills` | *(skills only)* |

Existing destinations are skipped unless `--force` is passed.

---

## Verify

```sh
sh -n install.sh
python3 -m unittest discover -s tests -v
```
