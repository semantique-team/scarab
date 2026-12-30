# Using SCARAB with Dragonfly

SCARAB is designed to match Dragonfly's native extension discovery (`crates/df-core/src/extend.rs`):

- **Skills** are installed into `.agents/skills/` (or `~/.agents/skills/` globally) and exposed through Dragonfly's `skill` tool and `/` menu.
- **Agents** are installed into `.dragonfly/agents/` (or `~/.config/dragonfly/agents/` globally) and exposed as subagents of Dragonfly's `task` tool.
- Read-only agents (`code-reviewer`, `architecture-reviewer`, `systems-auditor`, `ai-engineer`, `dragonfly-reviewer`) declare only read-only tools, so Dragonfly automatically treats them as read-only and lets them run safely in parallel.

## Quick install

```sh
cd /path/to/dragonfly
/path/to/scarab/install.sh --target dragonfly
```

For a single global setup shared across all your repositories:

```sh
/path/to/scarab/install.sh --target dragonfly --scope global
```

## Recommended parallel review inside Dragonfly

When finishing a feature branch in Dragonfly, invoke `dragonfly-reviewer` (and optionally `systems-auditor` or `ai-engineer` for specialized areas) in parallel before running:

```sh
cargo fmt --all -- --check
cargo clippy --all-targets -- -D warnings
cargo test
```

If you changed prompts, tool definitions, edit matching, or compaction, also run an eval suite with `df-eval` and compare JSONL outputs using `skills/agent-evals-and-gates/scripts/compare_eval_runs.py`.
