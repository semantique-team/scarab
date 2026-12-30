#!/usr/bin/env python3
"""Zero-dependency Clean Code complexity checker for Python, Rust, and JS/TS.

Flags overly long functions, deep indentation nesting, and broad silent error
handlers. Intended as a fast pre-review signal, not a hard linter replacement.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "target", "node_modules", "__pycache__", ".venv", "dist", "build"}
SUPPORTED_EXTS = {".py", ".rs", ".ts", ".tsx", ".js", ".jsx"}
RUST_FN_RE = re.compile(r"^\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:unsafe\s+)?fn\s+([A-Za-z_][A-Za-z0-9_]*)")
JS_FN_RE = re.compile(r"^\s*(?:export\s+)?(?:async\s+)?function\s+([A-Za-z_][A-Za-z0-9_]*)")


def iter_files(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_file() and p.suffix in SUPPORTED_EXTS:
            out.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if any(part in SKIP_DIRS for part in child.parts):
                    continue
                if child.is_file() and child.suffix in SUPPORTED_EXTS:
                    out.append(child)
    return out


def max_indent_level(lines: list[str], tab_width: int = 4) -> int:
    max_level = 0
    for line in lines:
        stripped = line.lstrip()
        if not stripped or stripped.startswith(("//", "#", "*", "/*")):
            continue
        spaces = len(line.expandtabs(tab_width)) - len(stripped)
        level = spaces // tab_width
        if level > max_level:
            max_level = level
    return max_level


def check_python(path: Path, text: str, max_lines: int, max_nesting: int) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    try:
        tree = ast.parse(text, filename=str(path))
    except SyntaxError as exc:
        findings.append({
            "file": str(path),
            "line": exc.lineno or 1,
            "kind": "syntax-error",
            "message": str(exc.msg),
        })
        return findings

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            end = getattr(node, "end_lineno", node.lineno) or node.lineno
            length = end - node.lineno + 1
            if length > max_lines:
                findings.append({
                    "file": str(path),
                    "line": node.lineno,
                    "kind": "long-function",
                    "message": f"function '{node.name}' is {length} lines (limit {max_lines})",
                })
            if len(node.args.args) > 6:
                findings.append({
                    "file": str(path),
                    "line": node.lineno,
                    "kind": "many-params",
                    "message": f"function '{node.name}' has {len(node.args.args)} parameters (limit 6)",
                })
        elif isinstance(node, ast.ExceptHandler):
            if node.type is None:
                findings.append({
                    "file": str(path),
                    "line": node.lineno,
                    "kind": "bare-except",
                    "message": "bare 'except:' swallows all exceptions including KeyboardInterrupt",
                })
            elif len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                findings.append({
                    "file": str(path),
                    "line": node.lineno,
                    "kind": "silent-except",
                    "message": "exception handler contains only 'pass'",
                })

    lines = text.splitlines()
    for idx, line in enumerate(lines, start=1):
        stripped = line.lstrip()
        if not stripped or stripped.startswith("#"):
            continue
        level = (len(line.expandtabs(4)) - len(stripped)) // 4
        if level > max_nesting:
            findings.append({
                "file": str(path),
                "line": idx,
                "kind": "deep-nesting",
                "message": f"indentation depth {level} exceeds limit {max_nesting}",
            })
            break
    return findings


def check_braced(
    path: Path, text: str, max_lines: int, max_nesting: int, fn_re: re.Pattern[str]
) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        match = fn_re.match(lines[i])
        if not match:
            i += 1
            continue
        name = match.group(1)
        start = i
        depth = 0
        opened = False
        j = i
        while j < len(lines):
            depth += lines[j].count("{")
            if "{" in lines[j]:
                opened = True
            depth -= lines[j].count("}")
            if opened and depth <= 0:
                break
            j += 1
        length = j - start + 1
        if opened and length > max_lines:
            findings.append({
                "file": str(path),
                "line": start + 1,
                "kind": "long-function",
                "message": f"function '{name}' is {length} lines (limit {max_lines})",
            })
        if opened:
            level = max_indent_level(lines[start : j + 1])
            if level > max_nesting + 1:
                findings.append({
                    "file": str(path),
                    "line": start + 1,
                    "kind": "deep-nesting",
                    "message": f"function '{name}' reaches indent depth {level} (limit {max_nesting + 1})",
                })
        i = j + 1
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check function length, nesting, and error hygiene.")
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument("--max-lines", type=int, default=80, help="Max function lines (default: 80)")
    parser.add_argument("--max-nesting", type=int, default=4, help="Max indent nesting depth (default: 4)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any finding is reported")
    args = parser.parse_args(argv)

    findings: list[dict[str, object]] = []
    for path in iter_files(args.paths):
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".py":
            findings.extend(check_python(path, text, args.max_lines, args.max_nesting))
        elif path.suffix == ".rs":
            findings.extend(check_braced(path, text, args.max_lines, args.max_nesting, RUST_FN_RE))
        else:
            findings.extend(check_braced(path, text, args.max_lines, args.max_nesting, JS_FN_RE))

    if args.json:
        print(json.dumps({"count": len(findings), "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']} [{f['kind']}] {f['message']}")
        print(f"Total findings: {len(findings)}")

    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
