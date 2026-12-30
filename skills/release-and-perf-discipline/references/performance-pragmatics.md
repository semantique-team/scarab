# Performance & Big-O Pragmatics

Measure before optimizing — intuition is wrong often enough to waste entire sprints.

## Rules
- **Profile first** — Locate the actual bottleneck (CPU, allocations, I/O, lock contention, network latency) with a measurement before changing code.
- **Watch algorithmic cliffs**:
  - Avoid nested O(n²) loops over unbounded collections when a map/set or sort works.
  - Eliminate **N+1 queries** — batch reads or join at the data layer.
  - Avoid unnecessary allocations, clones, and regex compilation inside hot loops.
- **Parallelize independent I/O** — Do not run independent network/disk calls serially when bounded concurrency is safe.
- **Cache intentionally** — Every cache needs a clear key, max size, TTL or invalidation rule, and hit-rate measurement; stale caches are correctness bugs.
- **Keep the readable version** when a micro-optimization stays inside measurement noise.
