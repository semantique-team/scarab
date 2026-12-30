# Design Brief

## Goal
One sentence describing the user-visible or engineering outcome.

## Non-goals
Explicitly list what this change will **not** touch or solve.

## Boundaries & Contracts
- **Owning module(s):** where the change lives.
- **Preconditions:** what callers must uphold.
- **Postconditions:** what the function/module guarantees on success and error.
- **Invariants:** state or type guarantees that must always hold.

## Reversibility & Risks
- Can this change be reverted cleanly in one commit?
- What external dependency, protocol, or schema assumption does it introduce?
- How does it fail closed or degrade safely?

## Verification
- Exact tests, checks, or evals that prove the contract holds.
