# Structured Outputs & Prompt-Injection Trust Boundaries

Treat LLM outputs as untrusted parser input and all external content as untrusted data.

## Structured Outputs & Parsing Resilience
- Define strict schemas (types, required fields, enums, bounds) for machine-consumed LLM outputs.
- Separate **deterministic code** (math, validation, permissions, state transitions) from **stochastic model calls** — never ask an LLM to enforce invariants code can check directly.
- On parse/schema failure, retry with a **bounded cap** (e.g., 1–2 retries) feeding back the exact validation error.
- Fail explicitly when retries are exhausted; never invent fake defaults to hide a malformed response.

## Prompt Injection & Trust Boundaries
- Clearly delimit system instructions from untrusted content (user uploads, web pages, emails, tool outputs, retrieved RAG chunks).
- Never concatenate raw external text into system prompts or let retrieved content execute privileged actions without deterministic validation or human approval.
- Apply least privilege to tools: read-only tasks get read-only tools; destructive or network actions require explicit trust/approval gates.
- Redact secrets before constructing prompts so they can never be echoed or exfiltrated via tool calls.
