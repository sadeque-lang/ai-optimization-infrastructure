#!/usr/bin/env python3
"""Untrusted-input, standard-library-only research scout worker.

Reads a bounded JSON batch from stdin and emits deterministic metadata checks.
It performs no network access, model calls, repository writes, or trust promotion.
"""
from __future__ import annotations
import json
import sys
from urllib.parse import urlsplit

MAX_INPUT_BYTES = 2_000_000
MAX_CANDIDATES = 500

def main() -> int:
    raw = sys.stdin.read(MAX_INPUT_BYTES + 1)
    if len(raw.encode("utf-8")) > MAX_INPUT_BYTES:
        raise ValueError("input batch exceeds size limit")
    batch = json.loads(raw)
    if not isinstance(batch, dict) or not isinstance(batch.get("candidates"), list):
        raise ValueError("invalid scout input")
    candidates = batch["candidates"]
    if len(candidates) > MAX_CANDIDATES:
        raise ValueError("candidate count exceeds limit")
    results = []
    for item in candidates:
        if not isinstance(item, dict):
            raise ValueError("candidate must be an object")
        url = item.get("source_url", "")
        parsed = urlsplit(url if isinstance(url, str) else "")
        checks = {
            "https_url": parsed.scheme == "https" and bool(parsed.hostname),
            "title_present": isinstance(item.get("title"), str) and bool(item["title"].strip()),
            "publisher_present": isinstance(item.get("source_name"), str) and bool(item["source_name"].strip()),
            "publication_date_present": bool(item.get("collected_date")),
        }
        results.append({
            "candidate_id": item.get("candidate_id", ""),
            "source_url": url,
            "checks": checks,
            "metadata_status": "metadata_complete" if all(checks.values()) else "metadata_incomplete",
            "review_status": "candidate_unverified",
        })
    print(json.dumps({"schema_version": 1, "results": results}, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
