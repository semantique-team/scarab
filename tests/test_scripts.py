"""Unit tests for SCARAB's zero-dependency stdlib helper scripts and installer."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPLEXITY = ROOT / "skills/clean-code-and-readability/scripts/check_complexity.py"
HAZARDS = ROOT / "skills/security-and-bounds/scripts/scan_hazards.py"
EVAL_CMP = ROOT / "skills/agent-evals-and-gates/scripts/compare_eval_runs.py"
INSTALLER = ROOT / "install.sh"


class ScriptsTest(unittest.TestCase):
    def test_check_complexity_flags_bare_except_and_long_fn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "sample.py"
            body = "\n".join(["    x = 1"] * 90)
            sample.write_text(
                f"def huge():\n{body}\n    try:\n        pass\n    except:\n        pass\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(COMPLEXITY), "--json", str(sample)],
                capture_output=True,
                text=True,
                check=True,
            )
            data = json.loads(proc.stdout)
            kinds = {f["kind"] for f in data["findings"]}
            self.assertIn("long-function", kinds)
            self.assertIn("bare-except", kinds)

    def test_scan_hazards_flags_plaintext_secret_and_skips_placeholder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "config.py"
            cfg.write_text(
                'API_KEY = "sk-live-1234567890abcdefghij"\n'
                'EXAMPLE_KEY = "your-api-key-placeholder-here"\n',
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(HAZARDS), "--json", str(cfg)],
                capture_output=True,
                text=True,
                check=True,
            )
            data = json.loads(proc.stdout)
            self.assertEqual(data["count"], 1)
            self.assertEqual(data["findings"][0]["severity"], "CRITICAL")

    def test_scan_hazards_flags_rust_prod_unwrap_but_skips_cfg_test(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rs = Path(tmp) / "lib.rs"
            rs.write_text(
                "pub fn bad() {\n"
                "    let x = Some(1).unwrap();\n"
                "    let _ = x;\n"
                "}\n"
                "#[cfg(test)]\n"
                "mod tests {\n"
                "    #[test]\n"
                "    fn ok() { let _ = Some(1).unwrap(); }\n"
                "}\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(HAZARDS), "--json", str(rs)],
                capture_output=True,
                text=True,
                check=True,
            )
            data = json.loads(proc.stdout)
            self.assertEqual(data["count"], 1)
            self.assertEqual(data["findings"][0]["kind"], "panic-shortcut")

    def test_compare_eval_runs_detects_noise_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.jsonl"
            cand = Path(tmp) / "cand.jsonl"
            base.write_text(
                '{"id":"t1","passed":true,"calls":4,"cost_usd":0.1}\n'
                '{"id":"t2","passed":false,"calls":6,"cost_usd":0.2}\n',
                encoding="utf-8",
            )
            cand.write_text(
                '{"id":"t1","passed":true,"calls":3,"cost_usd":0.08}\n'
                '{"id":"t2","passed":true,"calls":5,"cost_usd":0.15}\n',
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(EVAL_CMP), "--baseline", str(base), "--candidate", str(cand), "--json"],
                capture_output=True,
                text=True,
                check=True,
            )
            data = json.loads(proc.stdout)
            self.assertEqual(data["wins"], ["t2"])
            self.assertEqual(data["losses"], [])
            self.assertTrue(data["noise_warning"])

    def test_installer_dry_run_dragonfly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                ["sh", str(INSTALLER), "--target", "dragonfly", "--dry-run"],
                cwd=tmp,
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn(".agents/skills/", proc.stdout)
            self.assertIn(".dragonfly/agents/", proc.stdout)


if __name__ == "__main__":
    unittest.main()
