# Security & Bounds Checklist (Language-Agnostic)

## Secrets & Credentials
- Zero API keys, bearer tokens, passwords, or private keys hardcoded in source, tests, or configs.
- `.env` and local credential files ignored by git; commit only `.env.example` with empty/placeholder values.
- Logs, errors, and exception reports redact tokens, cookies, and authorization headers.
- Rotate any secret immediately if it was ever committed to git history.

## Resource Bounds & Timeouts
- Queues, channels, caches, and histories have explicit max size and overflow/eviction policy.
- HTTP/network reads and subprocess outputs enforce byte/line limits and timeouts.
- Retry loops have max attempts, backoff, and a total deadline.
- Pagination/batch queries are bounded.

## Error & Concurrency Safety
- No silent catches (`except: pass`, empty `catch {}`, ignored errors) or hidden fallback defaults.
- No production panics/unwraps on external or fallible input.
- No synchronous lock held across async `await` or blocking I/O.
- Subprocesses and background workers support cancellation and clean shutdown.
- Durable file writes use temp file + atomic rename.
