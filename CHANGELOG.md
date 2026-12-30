# Changelog

All notable changes to SCARAB will be documented in this file.

## [0.3.0] - 2026-12-30

### Added
- New skill `debugging-and-root-cause` (reproduce first, binary search / `git bisect`, root-cause fix, regression test).
- New skill `context-and-cost-engineering` (context hierarchy, anti-context-rot, verifiable grounding, model routing, timeouts, circuit breakers, fallbacks).
- Focused references: `api-and-data-evolution.md`, `dependency-hygiene.md`, `observability-and-logging.md`, `performance-pragmatics.md`, and `structured-outputs-and-trust.md`.

## [0.2.0] - 2026-12-30

### Changed
- Made all skills and agents **repository-agnostic and language-agnostic**.
- Replaced specialized agent list with `software-engineer`, `ai-engineer`, and `code-reviewer`.
- Renamed `defensive-systems-and-concurrency` to `security-and-bounds` and added plaintext API key/secret scanning to `scan_hazards.py`.
- Added core language-agnostic design patterns guide (`design-patterns.md`).

## [0.1.0] - 2026-12-30

### Added
- Initial public release of SCARAB modeled on [semantique-team/mantis](https://github.com/semantique-team/mantis).
