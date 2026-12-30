---
name: prompt-and-tool-design
description: Use when designing, editing, or auditing LLM system prompts, tool schemas, context compaction, or model-facing error messages to keep harnesses crisp, bounded, cache-friendly, and reliable.
---

Treat prompts, tool schemas, and tool outputs as production APIs consumed by a stochastic caller.

## When to use

- When adding or modifying a system prompt, tool definition, tool output formatter, or compaction logic.
- When debugging repeated malformed tool calls, retry loops, or cache misses.
- Not for unrelated UI copy or backend CRUD routes with no LLM boundary.

## Workflow

1. **Keep the system prompt minimal and stable**:
   - Put static instructions in the stable prefix to preserve prompt-cache hits; place volatile context (timestamps, dynamic lists, reminders) *after* the static prefix.
   - Remove redundant phrasing; every sentence costs tokens on every turn.
2. **Design strict, unambiguous tool schemas**:
   - Use clear names, concise descriptions, explicit types, and safe defaults; avoid overlapping tools that confuse selection.
   - Mark read-only vs mutating semantics accurately so permission gates and read-only subagents stay safe.
3. **Enforce bounded tool output contracts**:
   - Cap output lines and bytes (e.g., 2000 lines / 50 KiB) with clear truncation notice and optional spill file path.
   - Never dump unbounded raw logs, HTML, or binaries into model context.
4. **Return actionable failure hints**:
   - On edit mismatch, permission denial, or validation failure, tell the model *what* failed and *what to do next* (e.g., "read the file first", "match was not unique — include more context").
5. See [references/harness-and-tool-contracts.md](references/harness-and-tool-contracts.md) for compaction, replay, and provider compatibility rules.

## Stop rules

- Stop if a prompt change injects dynamic per-turn values into the cached prefix without a clear reason.
- Stop if a tool can return unbounded output into the conversation transcript.
- Stop if a tool schema change or prompt rewrite ships without an eval plan when an eval harness exists.

## Handoff

- **Requires:** prompt/tool diff and target model family constraints.
- **Produces:** bounded, cache-friendly prompt/tool contract with actionable error hints.
- **Next:** `agent-evals-and-gates` to verify behavior before merging.
- **On failure:** revert the prompt/tool edit and isolate one variable per eval run.
