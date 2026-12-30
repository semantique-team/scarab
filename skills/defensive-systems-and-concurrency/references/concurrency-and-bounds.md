# Concurrency & Bounds Checklist

## Resource Bounds
- Channels: bounded capacity with explicit full-queue policy (wait, drop oldest, or error).
- Buffers & tool output: explicit line/byte limits with truncation notice or spill file path.
- Caches & histories: explicit max entry count or byte budget plus eviction policy.
- Loops & retries: bounded attempts with jittered backoff and total deadline.

## Rust Async & Error Safety
- Zero `.unwrap()` / `.expect()` outside `#[cfg(test)]` modules or `tests/`.
- Drop synchronous `MutexGuard` / `RwLockGuard` before any `.await`; clone small values or use an async mutex only when truly required.
- Prefer structured errors (`thiserror` / typed enum) at library boundaries and contextual errors at app boundaries.
- Use `panic!` only for truly unreachable compile-time invariants (and document why).

## Subprocesses, Files & Network
- Enforce request and command timeouts.
- Place child processes in their own process group / Job Object so cancellation kills the tree.
- Write durable state to a temp file in the same directory and atomically rename.
- Verify TLS with the OS trust store; never disable certificate verification in production.
