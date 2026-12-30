"""Schema and read-only safety checks for SCARAB custom agents."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / "agents"
README_PATH = ROOT / "README.md"

KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REQUIRED_KEYS = {"name", "description", "tools", "model"}
READ_ONLY_AGENTS = {
    "code-reviewer",
    "architecture-reviewer",
    "systems-auditor",
    "ai-engineer",
    "dragonfly-reviewer",
}
MUTATING_TOOLS = {"edit", "write", "applypatch", "apply_patch"}
EXPECTED_AGENTS = READ_ONLY_AGENTS | {"refactor-coach"}


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening YAML frontmatter delimiter '---'")
    end_idx = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end_idx is None:
        raise ValueError("missing closing YAML frontmatter delimiter '---'")
    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if not line.strip():
            continue
        key, _, val = line.partition(":")
        meta[key.strip()] = val.strip().strip("'\"")
    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


class AgentsSchemaTest(unittest.TestCase):
    def test_expected_agents_present_and_valid(self) -> None:
        files = {p.stem for p in AGENTS_DIR.glob("*.md")}
        self.assertEqual(files, EXPECTED_AGENTS)
        for name in files:
            self.assertRegex(name, KEBAB_RE)
            self.assertNotIn(name, {"explore", "general"})

    def test_agent_frontmatter_and_read_only_tools(self) -> None:
        for agent_file in sorted(AGENTS_DIR.glob("*.md")):
            meta, body = parse_frontmatter(agent_file.read_text(encoding="utf-8"))
            self.assertEqual(set(meta.keys()), REQUIRED_KEYS, f"keys mismatch in {agent_file}")
            self.assertEqual(meta["name"], agent_file.stem, f"name mismatch in {agent_file}")
            self.assertTrue(meta["description"], f"empty description in {agent_file}")
            self.assertTrue(body.strip(), f"empty body in {agent_file}")
            tools = {t.strip().lower() for t in meta["tools"].split(",") if t.strip()}
            if agent_file.stem in READ_ONLY_AGENTS:
                overlap = tools & MUTATING_TOOLS
                self.assertFalse(overlap, f"read-only agent {agent_file.stem} has mutating tools: {overlap}")

    def test_readme_roster_matches_agents_dir(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        roster_section = readme.split("## Agents Roster", 1)[1].split("\n---\n", 1)[0]
        found = set(re.findall(r"\|\s*`([a-z0-9-]+)`\s*\|\s*(?:Read-only|Mutating)\s*\|", roster_section))
        files = {p.stem for p in AGENTS_DIR.glob("*.md")}
        self.assertEqual(found, files)


if __name__ == "__main__":
    unittest.main()
