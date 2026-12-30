# Core Design Patterns (Language-Agnostic Guide)

Use a pattern only when it removes concrete friction today — never to sound "architectural".

## Creational

| Pattern | Use when | Avoid when | Main pitfall |
| --- | --- | --- | --- |
| **Factory / Factory Method** | Object creation depends on config, runtime type, or hides multi-step setup across callers. | Only one concrete type exists and construction is trivial. | Extra indirection with zero variation. |
| **Builder** | Constructing an object with many optional parameters, invariants, or staged validation. | A struct/object literal with 2–4 fields is already clear. | Forgetting to validate invariants in `build()`. |
| **Singleton** | Truly unique process-wide resource (e.g., logger handle, immutable config, connection pool). | Sharing mutable app state across modules or tests. | Hidden global coupling; makes tests stateful and parallel runs flaky. Prefer explicit dependency injection instead. |

## Structural

| Pattern | Use when | Avoid when | Main pitfall |
| --- | --- | --- | --- |
| **Adapter** | Isolating a volatile external API, LLM provider, SDK, or legacy interface behind your own boundary. | Wrapping an internal class you already control just to rename methods. | Leaking vendor types through the adapter. |
| **Facade** | Giving callers one simple entry point over a noisy multi-step subsystem. | The subsystem already has a clean single interface. | Turning the facade into a giant god-object. |
| **Decorator** | Composing optional behaviors (retries, caching, logging, rate-limiting) without subclass explosion. | Only one fixed combination exists. | Deep wrapper stacks that obscure stack traces and order of execution. |

## Behavioral

| Pattern | Use when | Avoid when | Main pitfall |
| --- | --- | --- | --- |
| **Strategy** | Swapping algorithms/policies cleanly (e.g., backoff, parser, routing, ranking) behind a small interface. | One static algorithm with no expected variants. | Premature interface for a single implementation. |
| **Observer / Pub-Sub** | Multiple decoupled listeners react to events without the emitter knowing who listens. | A single direct callback is clearer and easier to trace. | Unbounded subscriber lists, memory leaks, or invisible execution order. |
| **Command** | Encapsulating actions for undo/redo, queueing, audit logs, or deferred execution. | A plain function call does the job. | Over-modeling simple CRUD operations. |
| **State** | An entity has explicit lifecycle modes with strict allowed transitions (prefer exhaustive enums/unions first). | Only a single boolean flag is needed. | Scattering state checks across unrelated conditionals. |

## Data & Boundary

| Pattern | Use when | Avoid when | Main pitfall |
| --- | --- | --- | --- |
| **Repository** | Isolating persistence/query details from domain logic so storage can be tested or swapped cleanly. | Thin scripts talking directly to a single table with no domain layer. | Leaky ORM models or generic `BaseRepository` bloat. |
| **Dependency Injection** | Passing collaborators (clock, HTTP client, store, secrets) explicitly so code is testable and decoupled. | Wiring a heavy DI container for a small project — constructor/function parameters are enough. | Magic runtime reflection hiding missing dependencies. |

## Anti-AI-Slop Rule

If you cannot name the exact pressure a pattern relieves (e.g., "3 optional providers", "undo stack", "multi-step invariant validation"), **do not introduce the pattern** — write a plain function or data structure.
