<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-white.png">
  <img src="docs/assets/logo.png" alt="SCARAB icon" width="96" height="96">
</picture>

# SCARAB

> Open-source, **language-agnostic** **Software & AI Engineering** skills and agents grounded in *The Pragmatic Programmer*, *Clean Code*, security hygiene, anti-AI-slop, and harness engineering — compatible with **Dragonfly**, **Claude Code**, **OpenCode**, **Antigravity**, and **Codex**.

Zero third-party runtime dependencies: every helper script uses Python 3.10+ stdlib only, and `install.sh` uses POSIX `sh`.

- **Organization:** [Semantique](https://github.com/semantique-team)
- **Sister repo (small local AI models):** [mantis](https://github.com/semantique-team/mantis)
- **License:** [Apache-2.0](LICENSE)
- **Playbook:** [docs/engineering-playbook.md](docs/engineering-playbook.md)
- **Changelog:** [CHANGELOG.md](CHANGELOG.md)

---

## Why SCARAB

SCARAB works for **any repository and any programming language**. It gives coding agents concrete, checkable discipline against the most common software and AI engineering failures:

- **Hardcoded constants & magic literals** mixed into business logic instead of separated config and named constants with units.
- **Plaintext API keys & leaked secrets** committed in source code, tests, configs, or logs.
- **AI slop** — bloated single-use wrappers, comments that restate the next line, speculative abstractions, filler prose, and fake fallbacks.
- **Blind debugging** and missing root-cause regression tests.
- **Unbounded queues, buffers, payloads, missing observability, and silent error catches**.
- **Prompt injection, context rot, runaway LLM costs, and vibe-based changes** shipped without structured output validation or eval gates.

---

## Engineering Flow

```text
0. design-orthogonality-and-contracts -> constants/config, contracts, API evolution, deps, patterns
1. clean-code-and-readability         -> cohesive code, anti-AI-slop, check_complexity.py
2. security-and-bounds                -> zero secrets, bounds, structured logging, scan_hazards.py
3. debugging-and-root-cause           -> reproduce, isolate (bisect), root-cause fix
4. testing-and-refactoring            -> deterministic tests, safe refactors, snapshot review
5. code-review-and-diff-hygiene       -> severity-ranked review report, clean commits
   ── AI engineering track ──
6. prompt-and-tool-design             -> cache prefix, strict schemas, structured outputs, trust bounds
7. context-and-cost-engineering       -> context hierarchy, grounding, model routing, fallbacks
8. agent-evals-and-gates              -> pre-registered eval gate, compare_eval_runs.py
   ── sign-off ──
9. release-and-perf-discipline         -> quality gates, Big-O/profiling, benches, doc sync
```

See [docs/engineering-playbook.md](docs/engineering-playbook.md) for the full workflow and failure routing.

---

## Skills Roster

| Stage | Skill | Track | Script (stdlib) | Purpose |
| --- | --- | --- | --- | --- |
| 0 | `design-orthogonality-and-contracts` | Software | — | Separate constants/config; DRY, contracts, design patterns, API evolution, dependency hygiene. |
| 1 | `clean-code-and-readability` | Software | `scripts/check_complexity.py` | Crisp names, cohesive functions, shallow nesting, and strict anti-AI-slop discipline. |
| 2 | `security-and-bounds` | Software | `scripts/scan_hazards.py` | Zero plaintext secrets, bounded resources, timeouts, and structured observability/logging. |
| 3 | `debugging-and-root-cause` | Software | — | Reproduce first, isolate faults (`git bisect`), fix root causes, lock with regression tests. |
| 4 | `testing-and-refactoring` | Software | — | Deterministic tests, edge cases, small green refactors, and eye-reviewed snapshots. |
| 5 | `code-review-and-diff-hygiene` | Software | — | Severity-ranked findings across SE & AI quality, concrete fixes, and single-purpose commits. |
| 6 | `prompt-and-tool-design` | AI Eng | — | Minimal cache-friendly prompts, strict tool schemas, structured outputs, prompt-injection safety. |
| 7 | `context-and-cost-engineering` | AI Eng | — | Context budget, anti-context-rot, verifiable grounding, model routing, timeouts, fallbacks. |
| 8 | `agent-evals-and-gates` | AI Eng | `scripts/compare_eval_runs.py` | Pre-register eval gates, compare JSONL runs against baselines, avoid small-suite noise traps. |
| 9 | `release-and-perf-discipline` | Release | — | Quality gates, Big-O & profiling pragmatics, machine-recorded benches, doc sync. |

Each skill is self-contained: copying a single `skills/<skill-id>/` directory into another repository leaves its instructions, references, templates, and script fully functional.

---

## Agents Roster

Custom subagents follow the markdown + YAML frontmatter format understood by **Dragonfly**, **Claude Code**, and **OpenCode**.

| Agent | Mode | Tools | Purpose |
| --- | --- | --- | --- |
| `software-engineer` | Mutating | `Read, Grep, Glob, Edit, Write, Bash` | Builds and refactors clean, language-agnostic code with separated constants, security hygiene, and zero AI slop. |
| `ai-engineer` | Mutating | `Read, Grep, Glob, Edit, Write, Bash` | Designs and audits AI engineering code: prompts, tool schemas, output caps, cache stability, secrets, and evals. |
| `code-reviewer` | Read-only | `Read, Grep, Glob, Bash` | Reviews both Software and AI Engineering quality: correctness, secrets, constants, Clean Code, anti-AI-slop, bounds, and tests. |

---

## Install

Clone SCARAB and run `install.sh` from any target repository (for `--scope project`) or anywhere (for `--scope global`):

```sh
git clone https://github.com/semantique-team/scarab.git
cd /path/to/your-repo

# Preview first (no files touched)
/path/to/scarab/install.sh --target dragonfly --dry-run

# Install both skills and agents into your client
/path/to/scarab/install.sh --target dragonfly
/path/to/scarab/install.sh --target opencode
/path/to/scarab/install.sh --target claude
/path/to/scarab/install.sh --target antigravity     # skills only
/path/to/scarab/install.sh --target codex           # skills only
/path/to/scarab/install.sh --target all             # deduplicated

# Global install, copy mode, or single skill/agent
/path/to/scarab/install.sh --target claude --scope global
/path/to/scarab/install.sh --target dragonfly --mode copy --skill security-and-bounds
/path/to/scarab/install.sh --target dragonfly --mode copy --agent code-reviewer
```

Default destination paths:

| Client | Skills (project / global) | Agents (project / global) |
| --- | --- | --- |
| Dragonfly | `.agents/skills` / `~/.agents/skills` | `.dragonfly/agents` / `~/.config/dragonfly/agents` |
| OpenCode | `.opencode/skills` / `~/.opencode/skills` | `.opencode/agents` / `~/.opencode/agents` |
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
