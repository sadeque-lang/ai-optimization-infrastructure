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
import re
import sqlite3
from pathlib import Path

from aiopt.collector import collect, export_csv, init_db, store_items, write_digest


EXCLUDED_TOPIC_PATTERNS = (
    (
        "Roblox exploit/executor or cheating tool",
        re.compile(
            r"\b(?:script executor|luau executor|roblox executor|aimbot|silent aim|"
            r"script hub|roblox[- ]hub[- ]script|keyless executor|auto[- ]?farm|"
            r"aim trainer script|script[- ]free|mod menu|anti[- ]?afk|"
            r"delta executor|script injection|executor)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "unrelated game/mod or browser-script repository",
        re.compile(r"\b(?:GTA\s*VI|roblox[- ]userscripts?|browser userscripts?)\b", re.IGNORECASE),
    ),
    (
        "employment listing unrelated to game development",
        re.compile(r"\b(?:internships?|job board|student jobs?|career listings?)\b", re.IGNORECASE),
    ),
    (
        "Steam account/achievement automation",
        re.compile(r"\b(?:steam game idler|achievement manager|trading card farming|playtime sync)\b", re.IGNORECASE),
    ),
)


def filter_topic_candidates(items: list[dict]) -> tuple[list[dict], list[tuple[dict, str]]]:
    """Remove obvious query noise; retain ambiguous candidates for human review."""
    accepted: list[dict] = []
    rejected: list[tuple[dict, str]] = []
    for item in items:
        text = " ".join(str(item.get(field, "")) for field in ("title", "source", "summary", "url"))
        reason = next(
            (label for label, pattern in EXCLUDED_TOPIC_PATTERNS if pattern.search(text)),
            None,
        )
        if reason:
            rejected.append((item, reason))
        else:
            accepted.append(item)
    return accepted, rejected


def run(config: dict, token: str | None = None, dry_run: bool = False) -> tuple[int, int]:
    github = config.get("github", {})
    queries = github.get("queries_by_batch", {})
    if not github.get("enabled") or not queries or not any(queries.values()):
        raise ValueError("Topic research requires enabled GitHub queries")
    query_stats = {}
    raw_items = collect(config, token=token, stats=query_stats)
    items, rejected = filter_topic_candidates(raw_items)
    if rejected:
        logging.info(
            "Topic quality filter excluded %d/%d candidates: %s",
            len(rejected), len(raw_items),
            dict((label, sum(reason == label for _, reason in rejected)) for label, _ in EXCLUDED_TOPIC_PATTERNS if any(reason == label for _, reason in rejected)),
        )
        for item, reason in rejected[:10]:
            logging.debug("Filtered topic candidate (%s): %s", reason, item.get("url") or item.get("title"))
    attempted = query_stats.get("github_queries_attempted", 0)
    succeeded = query_stats.get("github_queries_succeeded", 0)
    if attempted and succeeded == 0:
        raise RuntimeError(f"All {attempted} GitHub repository-search queries failed; refusing to publish a successful empty snapshot")
    if dry_run:
        return len(raw_items), 0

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
    return len(raw_items), inserted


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
