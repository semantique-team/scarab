#!/usr/bin/env python3
"""Zero-dependency hazard scanner for Rust, Python, and TS/JS.

Detects common systems & reliability hazards:
- Rust .unwrap() / .expect() outside #[cfg(test)] blocks and tests/ dirs
- Unbounded channel constructors
- Lock acquisition on the same line/window as .await
- Broad silent catches in Python/JS/TS
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "target", "node_modules", "__pycache__", ".venv", "dist", "build"}
SCAN_EXTS = {".rs", ".py", ".ts", ".tsx", ".js", ".jsx"}

UNWRAP_RE = re.compile(r"\.(unwrap|expect)\s*\(")
UNBOUNDED_RE = re.compile(r"\bunbounded_channel\s*\(|\bmpsc::channel\s*\(\s*\)")
LOCK_RE = re.compile(r"\.(lock|read|write)\s*\(")
EMPTY_CATCH_RE = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}")
BARE_EXCEPT_RE = re.compile(r"^\s*except\s*:")


def is_test_path(path: Path) -> bool:
    parts = {p.lower() for p in path.parts}
    return "tests" in parts or path.name.endswith("_test.py") or path.name.startswith("test_")


def scan_rust(path: Path, text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    if is_test_path(path):
        return findings

    lines = text.splitlines()
    in_cfg_test = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("#[cfg(test)]"):
            in_cfg_test = True
            continue
        if in_cfg_test:
            continue
        if stripped.startswith("//"):
            continue
        if UNWRAP_RE.search(line):
            findings.append({
                "file": str(path),
                "line": idx,
                "severity": "MAJOR",
                "kind": "rust-unwrap-expect",
                "message": "avoid .unwrap()/.expect() outside tests; propagate Result/Option",
            })
        if UNBOUNDED_RE.search(line):
            findings.append({
                "file": str(path),
                "line": idx,
                "severity": "MAJOR",
                "kind": "unbounded-channel",
                "message": "unbounded channel detected; prefer bounded capacity with backpressure",
            })
        if LOCK_RE.search(line) and ".await" in line:
            findings.append({
                "file": str(path),
                "line": idx,
                "severity": "MINOR",
                "kind": "lock-near-await",
                "message": "verify no synchronous lock guard is held across .await",
            })
    return findings


def scan_python_or_js(path: Path, text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for idx, line in enumerate(text.splitlines(), start=1):
        if path.suffix == ".py" and BARE_EXCEPT_RE.match(line):
            findings.append({
                "file": str(path),
                "line": idx,
                "severity": "MAJOR",
                "kind": "bare-except",
                "message": "bare 'except:' hides all errors including cancellation",
            })
        if path.suffix in {".js", ".jsx", ".ts", ".tsx"} and EMPTY_CATCH_RE.search(line):
            findings.append({
                "file": str(path),
                "line": idx,
                "severity": "MAJOR",
                "kind": "empty-catch",
                "message": "empty catch block swallows errors silently",
            })
    return findings


def iter_files(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_file() and p.suffix in SCAN_EXTS:
            out.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if any(part in SKIP_DIRS for part in child.parts):
                    continue
                if child.is_file() and child.suffix in SCAN_EXTS:
                    out.append(child)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scan source files for reliability and concurrency hazards.")
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any finding is reported")
    args = parser.parse_args(argv)

    findings: list[dict[str, object]] = []
    for path in iter_files(args.paths):
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".rs":
            findings.extend(scan_rust(path, text))
        else:
            findings.extend(scan_python_or_js(path, text))

    if args.json:
        print(json.dumps({"count": len(findings), "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']} [{f['severity']}] [{f['kind']}] {f['message']}")
        print(f"Total findings: {len(findings)}")

    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
