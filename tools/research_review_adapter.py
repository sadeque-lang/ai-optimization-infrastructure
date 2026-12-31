#!/usr/bin/env python3
"""CLI entrypoint for the read-only research review adapter."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from aiopt.automation.research import load_candidates, write_review_bundle


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, required=True, help="Collector SQLite snapshot")
    parser.add_argument("--output-dir", type=Path, default=Path("reports/research-review"))
    parser.add_argument("--limit", type=int, default=500)
    args = parser.parse_args(argv)
    if args.limit < 1:
        parser.error("--limit must be positive")
    candidates = load_candidates(args.database, limit=args.limit)
    paths = write_review_bundle(candidates, args.output_dir)
    summary = {
        "candidate_count": len(candidates),
        "topic_counts": {
            topic: sum(item.topic == topic for item in candidates)
            for topic in sorted({item.topic for item in candidates})
        },
        "review_status": "candidate_unverified",
        "database_read_only": True,
        "artifacts": paths,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
