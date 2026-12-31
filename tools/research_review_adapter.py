#!/usr/bin/env python3
"""CLI entrypoint for the read-only research review adapter."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from aiopt.automation.research import load_candidates, write_review_bundle


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, required=True, help="Collector SQLite snapshot")
    parser.add_argument("--output-dir", type=Path, default=Path("reports/research-review"))
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--collector-run-id", default="unknown")
    parser.add_argument("--adapter-commit", default="unknown")
    args = parser.parse_args(argv)
    if args.limit < 1:
        parser.error("--limit must be positive")
    candidates = load_candidates(args.database, limit=args.limit)
    paths = write_review_bundle(candidates, args.output_dir)
    output_files = {name: Path(path) for name, path in paths.items()}
    manifest = {
        "collector_run_id": args.collector_run_id,
        "adapter_commit": args.adapter_commit,
        "source_database_sha256": sha256(args.database),
        "candidate_count": len(candidates),
        "topic_counts": {
            topic: sum(item.topic == topic for item in candidates)
            for topic in sorted({item.topic for item in candidates})
        },
        "review_status": "candidate_unverified",
        "database_read_only": True,
        "output_sha256": {
            name: sha256(path) for name, path in output_files.items()
        },
    }
    manifest_path = args.output_dir / "run_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary = {
        "candidate_count": len(candidates),
        "topic_counts": manifest["topic_counts"],
        "review_status": manifest["review_status"],
        "database_read_only": True,
        "artifacts": {**paths, "manifest": str(manifest_path)},
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
