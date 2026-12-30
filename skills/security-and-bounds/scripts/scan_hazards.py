#!/usr/bin/env python3
"""Zero-dependency, language-agnostic security & reliability hazard scanner.

Detects:
- Potential plaintext API keys / hardcoded secrets across any source file
- Silent broad exception catches (Python bare except, JS/TS empty catch)
- Unbounded channel constructors and production panic shortcuts
- Lock usage directly alongside async .await
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "target", "node_modules", "__pycache__", ".venv", "dist", "build"}
SCAN_EXTS = {
    ".py", ".rs", ".ts", ".tsx", ".js", ".jsx", ".go", ".java",
    ".env", ".yaml", ".yml", ".toml", ".json", ".sh",
}

SECRET_PATTERNS = (
    ("hardcoded-api-key", re.compile(r"(?i)(?:api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token)\s*[:=]\s*['\"][A-Za-z0-9_\-./+=]{16,}['\"]")),
    ("provider-key-prefix", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})\b")),
    ("private-key-header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
)
PLACEHOLDER_RE = re.compile(r"(?i)(example|placeholder|your[_-]|dummy|fake|changeme|xxxx|redacted|<[^>]+>)")

UNWRAP_RE = re.compile(r"\.(unwrap|expect)\s*\(")
UNBOUNDED_RE = re.compile(r"\bunbounded_channel\s*\(|\bmpsc::channel\s*\(\s*\)")
LOCK_RE = re.compile(r"\.(lock|read|write)\s*\(")
EMPTY_CATCH_RE = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}")
BARE_EXCEPT_RE = re.compile(r"^\s*except\s*:")


def is_test_path(path: Path) -> bool:
    parts = {p.lower() for p in path.parts}
    return "tests" in parts or "test" in parts or path.name.endswith("_test.py") or path.name.startswith("test_")


def scan_secrets(path: Path, text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    if path.name.endswith(".example"):
        return findings
    for idx, line in enumerate(text.splitlines(), start=1):
        if PLACEHOLDER_RE.search(line):
            continue
        for kind, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                findings.append({
                    "file": str(path),
                    "line": idx,
                    "severity": "CRITICAL",
                    "kind": kind,
                    "message": "possible plaintext secret/API key; move to env var or secret manager",
                })
                break
    return findings


def scan_code(path: Path, text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    in_cfg_test = False
    is_test = is_test_path(path)
    for idx, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if path.suffix == ".rs":
            if stripped.startswith("#[cfg(test)]"):
                in_cfg_test = True
                continue
            if in_cfg_test or is_test or stripped.startswith("//"):
                continue
            if UNWRAP_RE.search(line):
                findings.append({
                    "file": str(path),
                    "line": idx,
                    "severity": "MAJOR",
                    "kind": "panic-shortcut",
                    "message": "avoid .unwrap()/.expect() outside tests; propagate errors explicitly",
                })
            if UNBOUNDED_RE.search(line):
                findings.append({
                    "file": str(path),
                    "line": idx,
                    "severity": "MAJOR",
                    "kind": "unbounded-channel",
                    "message": "unbounded channel detected; use bounded capacity with backpressure",
                })
            if LOCK_RE.search(line) and ".await" in line:
                findings.append({
                    "file": str(path),
                    "line": idx,
                    "severity": "MINOR",
                    "kind": "lock-near-await",
                    "message": "verify no synchronous lock guard is held across .await",
                })
        elif path.suffix == ".py" and BARE_EXCEPT_RE.match(line):
            findings.append({
                "file": str(path),
                "line": idx,
                "severity": "MAJOR",
                "kind": "bare-except",
                "message": "bare 'except:' swallows all exceptions including cancellation",
            })
        elif path.suffix in {".js", ".jsx", ".ts", ".tsx"} and EMPTY_CATCH_RE.search(line):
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
        if p.is_file() and (p.suffix in SCAN_EXTS or p.name.startswith(".env")):
            out.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if any(part in SKIP_DIRS for part in child.parts):
                    continue
                if child.is_file() and (child.suffix in SCAN_EXTS or child.name.startswith(".env")):
                    out.append(child)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scan files for plaintext secrets and reliability hazards.")
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any finding is reported")
    args = parser.parse_args(argv)

    findings: list[dict[str, object]] = []
    for path in iter_files(args.paths):
        text = path.read_text(encoding="utf-8", errors="replace")
        findings.extend(scan_secrets(path, text))
        findings.extend(scan_code(path, text))

    if args.json:
        print(json.dumps({"count": len(findings), "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']} [{f['severity']}] [{f['kind']}] {f['message']}")
        print(f"Total findings: {len(findings)}")

    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
