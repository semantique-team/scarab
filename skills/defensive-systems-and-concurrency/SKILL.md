---
name: defensive-systems-and-concurrency
description: Use when writing or auditing async, concurrent, I/O, or systems code (especially Rust) to enforce bounded resources, lock safety, cancellation, timeouts, and panic-free error propagation.
---

Bound every resource, fail loudly on impossible states, and never block or deadlock across async boundaries.

## When to use

- When implementing async tasks, channels, caches, background jobs, subprocesses, or network clients.
- Before merging changes to concurrency primitives, parsers, or filesystem writers.
- Not for pure layout or copy tweaks with no state, I/O, or resource impact.

## Workflow

1. **Bound every queue, buffer, cache, and retry loop**:
   - Specify explicit caps (bytes, lines, entries, depth, timeout, max retries).
   - Decide what happens at the cap: backpressure, spill file, eviction, or explicit error.
2. **Eliminate panics in production paths**:
   - Avoid `unwrap()` / `expect()` outside tests in Rust; avoid silent `except:` / empty `catch {}` in Python/TS.
   - Propagate typed errors with enough context to diagnose the failure without a debugger.
3. **Protect async concurrency**:
   - Never hold a synchronous `MutexGuard` / `RwLockGuard` across `.await`.
   - Ensure cancellation tokens propagate to child tasks and subprocesses (no orphaned trees).
   - Use atomic write-then-rename for persisted state and configs.
4. Run [scripts/scan_hazards.py](scripts/scan_hazards.py) on modified files:
   ```sh
   python3 scripts/scan_hazards.py path/to/file_or_dir
   ```
5. Review [references/concurrency-and-bounds.md](references/concurrency-and-bounds.md) for language-specific patterns and checks.

## Stop rules

- Stop if a channel, cache, ring buffer, or HTTP response body is read without an explicit upper bound.
- Stop if a lock guard can live across an `.await` point or across a blocking external call.
- Stop if a spawned child process or background task has no cancellation or shutdown path.

## Handoff

- **Requires:** implementation diff and module boundaries from `design-orthogonality-and-contracts`.
- **Produces:** hazard scan output and verified bounds/timeout/cancellation invariants.
- **Next:** `testing-and-refactoring` and `code-review-and-diff-hygiene`.
- **On failure:** fix the resource leak, panic path, or lock hazard before running performance checks.
