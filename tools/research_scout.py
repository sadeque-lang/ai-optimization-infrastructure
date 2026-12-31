#!/usr/bin/env python3
"""Run the deterministic isolated research scout against a collector snapshot."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from aiopt.automation.research import load_candidates
from aiopt.automation.scout import MAX_CANDIDATES, run_research_scout


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("reports/research-scout"))
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--timeout-seconds", type=int, default=30)
    args = parser.parse_args(argv)
    if args.limit < 1 or args.limit > MAX_CANDIDATES:
        parser.error(f"--limit must be between 1 and {MAX_CANDIDATES}")
    candidates = load_candidates(args.database, limit=args.limit)
    print(json.dumps(run_research_scout(candidates, args.output_dir,
                                       timeout_seconds=args.timeout_seconds), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
