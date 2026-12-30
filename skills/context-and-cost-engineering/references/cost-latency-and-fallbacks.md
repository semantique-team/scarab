# Cost, Latency & Fallback Discipline

## Model Routing
- Start with the **smallest model** that passes the task's eval gate (cheap classification, extraction, routing, formatting).
- Escalate to larger reasoning models only when evals prove the smaller tier falls short.
- Keep provider-specific adapters thin so switching models stays reversible.

## Timeouts, Retries & Circuit Breakers
- Set explicit per-call timeout and total turn deadline.
- Retry only transient errors (rate limits, 5xx, network resets) with jittered backoff and a strict max attempt cap.
- Open a circuit breaker (fail fast or degrade) after repeated consecutive upstream failures instead of burning quota.

## Budgets & Graceful Degradation
- Track input tokens, cached tokens, output tokens, wall time, and cost per task.
- Cap max output tokens and max tool-call loops per turn.
- Define honest fallback behavior on outage (e.g., return cached/deterministic result or clear actionable error — never silently fabricate an answer).
