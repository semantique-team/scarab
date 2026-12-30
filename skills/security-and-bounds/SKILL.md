---
name: security-and-bounds
description: Use when writing or auditing code in any language to eliminate plaintext API keys/secrets, bound queues/buffers/payloads, enforce timeouts and cancellation, and keep logging safe and structured.
---

Keep secrets out of source code and logs, bound every resource, and fail safely with explicit context.

## When to use

- Before committing code that handles credentials, env vars, HTTP calls, files, subprocesses, caches, queues, logging, or async tasks.
- During code review of any repository, regardless of programming language.
- Not for pure copy or comment tweaks with no runtime, config, or secret impact.

## Workflow

1. **Zero plaintext secrets**:
   - Never hardcode API keys, tokens, passwords, or private keys in code, configs, tests, or docs.
   - Read secrets from environment variables or a secret manager; fail loudly at startup when a required secret is missing.
2. **Bound every resource**:
   - Put explicit caps on queues, buffers, caches, HTTP payloads, tool outputs, and retry loops.
   - Define the overflow policy (backpressure, truncation notice, eviction, or explicit error).
3. **Protect execution, concurrency & observability**:
   - Set timeouts on network calls and subprocesses; propagate cancellation cleanly.
   - Never swallow errors silently or hold synchronous locks across async awaits.
   - Emit structured logs with correlation IDs and zero secrets/PII — see [references/observability-and-logging.md](references/observability-and-logging.md).
4. Run [scripts/scan_hazards.py](scripts/scan_hazards.py) on modified files:
   ```sh
   python3 scripts/scan_hazards.py path/to/file_or_dir
   ```
5. Review [references/security-and-bounds-checklist.md](references/security-and-bounds-checklist.md) for the full language-agnostic checklist.

## Stop rules

- Stop immediately if a real or realistic API key, token, or credential appears in code, tests, fixtures, logs, or git diff.
- Stop if an external response body, queue, cache, or retry loop has no explicit upper bound.
- Stop if an error handler silently hides a failure or security check.

## Handoff

- **Requires:** changed files or target directory.
- **Produces:** hazard scan output and verified secret/bound/timeout/logging invariants.
- **Next:** `testing-and-refactoring` and `code-review-and-diff-hygiene`.
- **On failure:** move secrets to env/vault (and rotate if exposed), add bounds/timeouts, and re-run the scanner.
