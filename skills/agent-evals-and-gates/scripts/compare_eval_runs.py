#!/usr/bin/env python3
"""Zero-dependency JSONL eval run comparator.

Compares baseline vs candidate agent eval JSONL files on shared task IDs.
Expected fields per JSON line (missing optional fields are gracefully skipped):
  id (str), passed (bool), calls (int), malformed (int),
  cache_hit (float 0..1), cost_usd (float), wall_ms (float)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def load_jsonl(path: Path) -> dict[str, dict[str, object]]:
    rows: dict[str, dict[str, object]] = {}
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        obj = json.loads(stripped)
        if "id" not in obj:
            raise ValueError(f"{path}:{idx}: missing required 'id' field")
        rows[str(obj["id"])] = obj
    return rows


def mean_field(rows: list[dict[str, object]], key: str) -> float | None:
    vals = [float(r[key]) for r in rows if key in r and isinstance(r[key], (int, float))]
    if not vals:
        return None
    return sum(vals) / len(vals)


def summarize(rows: list[dict[str, object]]) -> dict[str, float | int | None]:
    n = len(rows)
    passed = sum(1 for r in rows if bool(r.get("passed")))
    return {
        "n": n,
        "passed": passed,
        "pass_rate": (passed / n) if n else 0.0,
        "mean_calls": mean_field(rows, "calls"),
        "mean_malformed": mean_field(rows, "malformed"),
        "mean_cache_hit": mean_field(rows, "cache_hit"),
        "total_cost_usd": sum(float(r["cost_usd"]) for r in rows if isinstance(r.get("cost_usd"), (int, float))),
        "mean_wall_ms": mean_field(rows, "wall_ms"),
    }


def compare(baseline: dict[str, dict[str, object]], candidate: dict[str, dict[str, object]]) -> dict[str, object]:
    shared = sorted(set(baseline) & set(candidate))
    if not shared:
        raise ValueError("no overlapping task IDs between baseline and candidate")
    b_rows = [baseline[k] for k in shared]
    c_rows = [candidate[k] for k in shared]
    b_sum = summarize(b_rows)
    c_sum = summarize(c_rows)
    wins = [k for k in shared if bool(candidate[k].get("passed")) and not bool(baseline[k].get("passed"))]
    losses = [k for k in shared if bool(baseline[k].get("passed")) and not bool(candidate[k].get("passed"))]
    pass_delta = float(c_sum["pass_rate"]) - float(b_sum["pass_rate"])  # type: ignore[arg-type]
    return {
        "shared_tasks": len(shared),
        "only_in_baseline": sorted(set(baseline) - set(candidate)),
        "only_in_candidate": sorted(set(candidate) - set(baseline)),
        "baseline": b_sum,
        "candidate": c_sum,
        "pass_rate_delta": round(pass_delta, 4),
        "wins": wins,
        "losses": losses,
        "noise_warning": len(shared) < 30 and abs(len(wins) - len(losses)) <= 1,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare two JSONL agent eval runs on shared tasks.")
    parser.add_argument("--baseline", required=True, help="Baseline JSONL file")
    parser.add_argument("--candidate", required=True, help="Candidate JSONL file")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    result = compare(load_jsonl(Path(args.baseline)), load_jsonl(Path(args.candidate)))
    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    b = result["baseline"]
    c = result["candidate"]
    print(f"Shared tasks: {result['shared_tasks']}")
    print(f"Baseline pass:  {b['passed']}/{b['n']} ({b['pass_rate']:.1%})")  # type: ignore[index]
    print(f"Candidate pass: {c['passed']}/{c['n']} ({c['pass_rate']:.1%})")  # type: ignore[index]
    print(f"Delta:          {result['pass_rate_delta']:+.1%} (wins={len(result['wins'])}, losses={len(result['losses'])})")  # type: ignore[arg-type]
    if result["noise_warning"]:
        print("Warning: small suite and <=1 net task flip; treat this delta as a tie until repeated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
