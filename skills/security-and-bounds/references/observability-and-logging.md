# Observability & Logging Hygiene

Logs should answer *what happened, to which request, and why* — without leaking secrets or drowning operators in noise.

## Rules
- **Structured logs** — Emit key-value / JSON logs in services instead of ad-hoc `print()` / `console.log()` calls.
- **Correlation IDs** — Attach a request, trace, job, or session ID at the entry boundary and propagate it across async calls and downstream services.
- **Consistent levels**:
  - `debug`: high-volume diagnostic detail (off by default in production).
  - `info`: meaningful lifecycle events (startup, job finished, state transition).
  - `warn`: unexpected but recoverable conditions (retry, fallback, threshold crossed).
  - `error`: failed operations requiring attention (include actionable context).
- **Zero secrets or PII** — Redact API keys, tokens, cookies, passwords, and personal data before logging.
- **Critical metrics** — Track error counts, latencies (p50/p95), queue depth, and retry/fallback rates for key flows.
