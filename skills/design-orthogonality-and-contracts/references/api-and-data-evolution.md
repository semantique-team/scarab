# API & Data Contract Evolution

Breaking a live contract silently is worse than missing a feature. Evolve schemas and APIs so old and new callers survive the rollout.

## Core Rules
- **Additive changes first** — Add optional fields or new endpoints before removing or renaming old ones.
- **Idempotency** — Mutating endpoints, webhooks, and jobs should accept an idempotency key or be safely repeatable without duplicating side effects.
- **Explicit versioning** — Version public APIs, event payloads, and serialized file formats when breaking changes are unavoidable; document deprecation timelines.
- **Expand-and-contract migrations** (zero downtime):
  1. **Expand**: add new column/field/table (nullable or with safe default).
  2. **Dual-write / backfill**: write both old and new formats; backfill existing rows safely in bounded batches.
  3. **Switch reads**: move readers to the new format and verify.
  4. **Contract**: remove old column/field/code only after all readers have migrated.
- **Never break clients silently** — Validate unknown/missing fields intentionally and return clear error codes with actionable messages.
