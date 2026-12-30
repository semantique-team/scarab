# Dependency Hygiene

Every dependency is code you own forever without having written it.

## Before Adding a Library
1. **Stdlib check** — Can ~20 lines of standard library or an existing repo utility solve this cleanly?
2. **Maintenance check** — Recent commits/releases, active issue triage, healthy contributor base?
3. **License & footprint** — Compatible license, minimal transitive tree, acceptable binary/bundle size?
4. **Security surface** — Does it pull in network, native/C, or dynamic eval code you do not need?

## Ongoing Rules
- Always commit the lockfile (`Cargo.lock`, `package-lock.json`, `pnpm-lock.yaml`, `uv.lock`).
- Remove unused dependencies promptly — no ghost packages left behind after refactors.
- Pin exact versions for critical build/runtime tools; isolate third-party APIs behind thin adapters so replacements stay reversible.
- Run vulnerability audits (`cargo audit`, `npm audit`, `pip-audit`) before releases.
