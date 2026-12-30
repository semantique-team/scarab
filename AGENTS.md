# Working on SCARAB

Instructions for people and coding agents contributing to this repository.

## Conventions

- One logical change per commit using conventional commits (`feat(skills): …`, `feat(agents): …`, `fix(scripts): …`, `docs: …`, `test: …`).
- Zero third-party runtime dependencies: every helper script uses Python 3.10+ stdlib only, and `install.sh` uses POSIX `sh`.
- Every skill lives under `skills/<kebab-id>/SKILL.md`, is fully self-contained (no cross-skill imports), starts its `description` with `Use `, stays within 100 body lines, and includes `## When to use`, `## Workflow`, `## Stop rules`, and `## Handoff`.
- Every agent lives under `agents/<kebab-id>.md` with YAML frontmatter compatible with Dragonfly, Claude Code, and OpenCode (`name`, `description`, `tools`, `model`).
- Read-only reviewer agents must never be granted mutating tools (`Edit`, `Write`, `ApplyPatch`).
- Update `README.md` rosters whenever you add or remove a skill or agent.

## Verify before committing

```sh
sh -n install.sh
python3 -m unittest discover -s tests -v
```
