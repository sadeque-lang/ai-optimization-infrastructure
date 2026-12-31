"""Run the isolated Roblox/Steam public GitHub discovery lane.

This deliberately bypasses the global AI-only relevance gate for this lane,
because game-development repositories are not necessarily AI-labelled.
Discovery scores remain heuristics and every row is unverified.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sqlite3
from pathlib import Path

from aiopt.collector import collect, export_csv, init_db, store_items, write_digest


def run(config: dict, token: str | None = None, dry_run: bool = False) -> tuple[int, int]:
    github = config.get("github", {})
    queries = github.get("queries_by_batch", {})
    if not github.get("enabled") or not queries or not any(queries.values()):
        raise ValueError("Topic research requires enabled GitHub queries")
    query_stats = {}
    items = collect(config, token=token, stats=query_stats)
    attempted = query_stats.get("github_queries_attempted", 0)
    succeeded = query_stats.get("github_queries_succeeded", 0)
    if attempted and succeeded == 0:
        raise RuntimeError(f"All {attempted} GitHub repository-search queries failed; refusing to publish a successful empty snapshot")
    if dry_run:
        return len(items), 0

    output = config.get("output", {})
    db_path = Path(output.get("sqlite_path", "data/research.sqlite3"))
    csv_path = Path(output.get("csv_path", "data/research.csv"))
    digest_path = Path(output.get("weekly_digest_path", "reports/weekly_digest.md"))
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        init_db(conn)
        filters = dict(config.get("filters", {}))
        # This is an isolated game-development lane; do not inherit the
        # general collector's AI-only relevance requirement.
        filters["require_ai_relevance"] = False
        inserted = store_items(
            conn,
            items,
            int(filters.get("min_evidence_tier", 3)),
            filters,
        )
        export_csv(conn, csv_path)
        write_digest(conn, digest_path, 7)
    return len(items), inserted


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="config.topic_research.json")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s %(message)s",
    )
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    discovered, inserted = run(config, token=os.getenv("GITHUB_TOKEN"), dry_run=args.dry_run)
    mode = "Dry run: discovered" if args.dry_run else "Discovered"
    print(f"{mode} {discovered}; inserted {inserted}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
