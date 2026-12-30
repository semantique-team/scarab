# Safe Refactoring Catalog

- **Extract Function** when a block forms a cohesive step or duplicates logic; keep the original name meaningful.
- **Replace Nested Conditional with Guard Clauses** to pull edge/error exits to the top and flatten the happy path.
- **Introduce Parameter Object** when 4+ arguments travel together across functions.
- **Encapsulate Boundary Adapter** to isolate external SDKs, wire formats, or OS quirks behind a narrow interface.
- **Replace Magic Numbers with Named Constants** encoding units and source (`MAX_SPILL_BYTES`, `TURN_TIMEOUT_MS`).
- **Delete Dead Code** instead of commenting it out — version control keeps history.
