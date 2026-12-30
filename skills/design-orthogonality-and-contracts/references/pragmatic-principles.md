# Pragmatic Programmer Principles (Actionable Checks)

| Principle | Concrete check | Smell to reject |
| --- | --- | --- |
| **DRY (Don't Repeat Yourself)** | Every piece of knowledge (schema, threshold, protocol rule) has one authoritative source. | Copy-pasted logic or duplicated constants that drift silently. |
| **Orthogonality** | Editing one concern (e.g., provider transport) leaves unrelated concerns (e.g., TUI rendering) untouched. | Shotgun surgery across unrelated files for a local change. |
| **Design by Contract** | Preconditions, postconditions, and invariants are enforced by types and explicit error returns. | Silent fallbacks that mask violated assumptions. |
| **Reversibility** | Volatile choices (LLM provider, storage engine, UI toolkit) sit behind small adapters. | Leaking vendor wire formats through core domain types. |
| **Tracer Bullets** | Build the smallest vertical slice end-to-end and verify it before broadening scope. | Speculative frameworks built before the first real caller works. |
| **Crash Early** | Fail loudly with actionable context on impossible states (never hide corruption). | Catch-all handlers returning empty defaults on invariant violations. |
| **Tell, Don't Ask** | Methods encapsulate state transitions instead of exposing mutable internals for callers to orchestrate. | Long chains of getters followed by external mutation. |
| **Broken Windows** | Fix small defects in the code you touch when safe, or log them explicitly — never normalize sloppy patterns. | Copying a known bad pattern because "the file already does it". |
| **Estimate & Measure** | Record baseline measurements before claiming a speedup or size reduction. | Unverified "this should be faster" claims. |
