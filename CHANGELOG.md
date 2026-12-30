# Changelog

All notable changes to SCARAB will be documented in this file.

## [0.2.0] - 2026-12-30

### Changed
- Made all skills and agents **repository-agnostic and language-agnostic**.
- Replaced specialized agent list with the focused trio: `software-engineer`, `ai-engineer`, and `code-reviewer` (read-only across both SE and AI quality).
- Renamed `defensive-systems-and-concurrency` to `security-and-bounds` and added plaintext API key/secret scanning to `scan_hazards.py`.
- Strengthened separation of constants/config from logic and anti-AI-slop rules across `design-orthogonality-and-contracts`, `clean-code-and-readability`, and `code-review-and-diff-hygiene`.
- Removed repo-specific `dragonfly-reviewer` and `docs/dragonfly-guide.md`.

## [0.1.0] - 2026-12-30

### Added
- Initial public release of SCARAB modeled on [semantique-team/mantis](https://github.com/semantique-team/mantis).
- 8 self-contained Software & AI Engineering skills and 3 zero-dependency Python 3.10+ stdlib checkers.
- POSIX `install.sh` supporting `dragonfly`, `opencode`, `claude`, `antigravity`, `codex`, and `all` targets for both skills and agents.
- Schema, script, and installer verification tests plus GitHub Actions CI.
