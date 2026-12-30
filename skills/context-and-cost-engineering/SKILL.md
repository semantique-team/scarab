---
name: context-and-cost-engineering
description: Use when building or tuning LLM features and agents to manage context budgets, prevent context rot, enforce verifiable grounding, route models by task cost/latency, and add safe fallbacks.
---

Context is finite working memory — curate what enters it, verify what leaves it, and budget every call.

## When to use

- When designing RAG, multi-turn agent loops, compaction, summarization, or model routing.
- When token costs, latency, timeouts, or hallucinated citations start creeping up.
- Not for pure non-AI modules with no model boundary.

## Workflow

1. **Apply a context hierarchy**:
   - Keep **stable instructions** in the cached prefix.
   - Keep **active task facts and exact code/data snippets** verbatim.
   - **Compress or summarize** old history and **truncate/spill** bulky tool outputs with pointers to fetch on demand.
2. **Prevent context rot and ungrounded answers**:
   - Prefer on-demand retrieval/reading over dumping entire repos or documents into context.
   - Require verifiable citations (exact file paths, line ranges, URLs, or tool outputs); never assert facts about files you did not read.
3. **Budget cost, latency, and fallbacks** (see [references/cost-latency-and-fallbacks.md](references/cost-latency-and-fallbacks.md)):
   - Route simple classification/extraction/formatting tasks to smaller, faster models; reserve frontier models for hard reasoning.
   - Enforce per-call timeouts, bounded retries, circuit breakers, and per-task token/cost limits.
4. **Track metrics per task**:
   - Record input/output tokens, cache-hit rate, latency, retries, and fallback triggers so regressions show up immediately.

## Stop rules

- Stop if full logs, HTML, or large files are pasted unconditionally into every prompt turn.
- Stop if a model answer cites a file, API, or behavior without inspecting it first.
- Stop if an LLM call runs without a timeout, retry cap, or cost/token ceiling.

## Handoff

- **Requires:** target workflow, model/provider constraints, and latency/cost budget.
- **Produces:** bounded context policy, grounding rules, and routing/fallback contract.
- **Next:** `agent-evals-and-gates` to verify quality, cost, and latency together.
- **On failure:** reduce context noise or tighten retrieval before switching to a larger model.
