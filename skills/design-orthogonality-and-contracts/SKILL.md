---
name: design-orthogonality-and-contracts
description: Use before implementing a non-trivial feature, module, or refactor in any language to separate constants/config, lock scope, define contracts, and preserve orthogonality and reversibility.
---

Design the smallest orthogonal, reversible change before editing code.

## When to use

- Before adding a new module, service, interface, or public API in any repository.
- When a proposed change touches more than two subsystems or introduces a new dependency.
- Not for trivial one-line bug fixes with an obvious local cause.

## Workflow

1. Copy [templates/design-brief.md](templates/design-brief.md) into your plan or PR description when the change is architectural; for smaller tasks, state the same five bullets inline.
2. **Separate configuration and constants from logic**:
   - Extract limits, timeouts, URLs, retry counts, and domain strings into named constants or typed config modules with explicit units (`timeout_ms`, `max_bytes`, `max_retries`).
   - Keep business logic free of magic numbers and environment-specific literals.
3. Check **orthogonality** and **single source of truth (DRY)**:
   - One concept, one authoritative representation; avoid mirroring derived state that can drift.
   - Verify changing module A does not force unrelated edits in module B.
4. Define **Design by Contract** at the boundary:
   - Preconditions (what callers guarantee), postconditions (what the callee guarantees), and invariants (what never breaks).
   - Express invariants in types first instead of runtime comments.
5. Apply **reversibility**, **tracer bullets**, and **YAGNI**:
   - Prefer thin end-to-end slices that can be compiled, tested, and reverted independently.
   - Keep external vendors, models, or UI frameworks behind narrow adapters; skip abstractions with a single caller.
6. See [references/pragmatic-principles.md](references/pragmatic-principles.md) and [references/design-patterns.md](references/design-patterns.md) (Singleton, Builder, Factory, Strategy, Adapter, Observer, Decorator, State, Repository, DI — plus when *not* to use them).

## Stop rules

- Stop if the change requires editing an unrelated module solely because responsibilities are tangled — propose a clean seam first.
- Stop if a new dependency can be replaced by a few lines of stdlib or an existing repo utility.
- Stop if configuration or magic constants are scattered across multiple call sites.

## Handoff

- **Requires:** problem statement, relevant repository rules (`AGENTS.md`), and existing design docs.
- **Produces:** concise design brief with scope, contracts, invariants, and non-goals.
- **Next:** `clean-code-and-readability` and `security-and-bounds` during implementation.
- **On failure:** shrink the slice to a reversible tracer bullet before adding features.
