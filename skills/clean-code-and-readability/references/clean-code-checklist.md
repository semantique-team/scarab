# Clean Code Checklist

## Names
- Does every symbol reveal intent without needing a comment?
- Are units encoded when ambiguous (`timeout_ms`, `max_bytes`, `budget_tokens`)?
- Are similar concepts named consistently across the module?

## Functions
- Can you understand the function in one screen (~50–80 lines)?
- Are parameter lists short (group related options into a struct/config object)?
- No boolean flag parameters that switch a function between two unrelated behaviors?

## Control Flow
- Guard clauses used for invalid/empty inputs?
- Nesting depth ≤ 3–4 in business logic?
- Exhaustive match/switch over enums instead of brittle string checks?

## Errors & Side Effects
- Failures propagate with actionable context (what failed, key identifier, why)?
- No silent `catch {}`, bare `except:`, or discarded `Result`/`Promise` values?
- No hidden mutation inside getters or formatters?

## Comments & Dead Code
- No commented-out code left behind?
- No unused imports, variables, or unreachable branches?
- Comments explain *why* (constraints, invariants, trade-offs), never *what*.
