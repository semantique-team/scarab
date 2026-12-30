# Contributing to SCARAB

Thanks for helping sharpen the skills and agents we use to build reliable software and AI systems.

## Grounding bar

Every rule in a skill or agent should earn its tokens. Prefer concrete, checkable guidance tied to real engineering failures (e.g., silent error swallowing, unbounded queues, unverified prompt edits, leaky abstractions) over generic advice.

## Pull request checklist

1. Keep each PR focused on one logical change.
2. Keep every skill self-contained (zero cross-skill imports, zero third-party Python packages).
3. Keep `SKILL.md` bodies at or below 100 lines; put detailed catalogs and checklists in `references/`.
4. Keep reviewer agents strictly read-only (`Read, Grep, Glob` and optionally `Bash`).
5. Update `README.md` if you add, rename, or remove a skill or agent.
6. Pass CI checks locally:
   ```sh
   sh -n install.sh
   python3 -m unittest discover -s tests -v
   ```

## License

By contributing, you agree that your contributions will be licensed under the [Apache-2.0 License](LICENSE).
