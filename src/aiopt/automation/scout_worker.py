#!/usr/bin/env python3
"""Untrusted-input, standard-library-only research scout worker.

Reads a bounded UTF-8 JSON batch from stdin and emits deterministic metadata checks.
It performs no network access, model calls, repository writes, or trust promotion.
"""
from __future__ import annotations

import json
import sys
from urllib.parse import urlsplit

MAX_INPUT_BYTES = 2_000_000
MAX_CANDIDATES = 500


def _valid_https_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
        port = parsed.port  # Raises ValueError for malformed/out-of-range ports.
        return (
            parsed.scheme == "https"
            and bool(parsed.hostname)
            and parsed.username is None
            and parsed.password is None
            and (port is None or 1 <= port <= 65535)
        )
    except ValueError:
        return False


def main() -> int:
    raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        raise ValueError("input batch exceeds size limit")
    batch = json.loads(raw.decode("utf-8"))
    if not isinstance(batch, dict) or not isinstance(batch.get("candidates"), list):
        raise ValueError("invalid scout input")
    candidates = batch["candidates"]
    if len(candidates) > MAX_CANDIDATES:
        raise ValueError("candidate count exceeds limit")
    results = []
    for item in candidates:
        if not isinstance(item, dict):
            raise ValueError("candidate must be an object")
        checks = {
            "https_url": _valid_https_url(item.get("source_url", "")),
            "title_present": isinstance(item.get("title"), str) and bool(item["title"].strip()),
            "publisher_present": isinstance(item.get("source_name"), str) and bool(item["source_name"].strip()),
            "collection_date_present": bool(item.get("collected_date")),
        }
        results.append({
            "candidate_id": item.get("candidate_id", ""),
            "source_url": item.get("source_url", ""),
            "checks": checks,
            "metadata_status": "metadata_complete" if all(checks.values()) else "metadata_incomplete",
            "review_status": "candidate_unverified",
        })
    sys.stdout.buffer.write(json.dumps(
        {"schema_version": 1, "results": results}, sort_keys=True,
        ensure_ascii=False, separators=(",", ":")
    ).encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
