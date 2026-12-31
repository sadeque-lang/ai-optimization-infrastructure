# Research Collector Adapter Status

Last reviewed: 2026-12-31

| Adapter | Status | Notes |
|---|---|---|
| RSS / Atom | Implemented | Per-feed batch labels and item caps; SQLite deduplication, atomic CSV export and Markdown digests. |
| arXiv API | Implemented | Public Atom API queries from config; failures are logged without stopping other sources. |
| GitHub repository search | Implemented | Public repository search API; optional GITHUB_TOKEN improves authenticated rate limits. |
| YouTube | Not implemented | Explicitly disabled in config; do not assume channel collection occurs. |
| Instagram | Disabled / not implemented | No scraping or login automation. |
| Google News RSS | Not implemented | Candidate future adapter; aggregator results require canonical-source resolution. |

## Research intelligence adapter

- Implemented in `src/aiopt/automation/research.py`.
- Reads collector SQLite snapshots in read-only mode.
- Routes candidates deterministically to AI research, Computer Vision, Roblox, Steam/co-op, or platform topics.
- Preserves source URL, publisher, collection date, discovery signals, and candidate status.
- Writes a Markdown review queue, JSON candidate snapshot, and JSONL proposed review tasks to a separate output directory.
- Proposed tasks have no allowed tools and require human approval.
- A real collector snapshot validation loaded 140 rows from artifact `18292808191` (workflow run `52877449348`). Topic counts: 106 AI research, 28 Computer Vision, 4 platform, 2 Steam/co-op, 0 Roblox. The SQLite row count and SHA-256 were unchanged. All candidates remain `candidate_unverified`.
- Four adapter unit-test scenarios passed in the local snapshot validation. The full repository quality workflow is still to be confirmed by PR CI.

See [RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md](RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md) for the detailed evidence and limits.

## Evidence and safety

Evidence tiers and scores are lexical discovery heuristics, not source verification. They do not establish peer review, reproducibility, rights, or factual accuracy. They do not promote trust. Preserve source metadata and inspect claims before promoting them into the verified-source catalogue.

Do not bypass paywalls, logins, robots restrictions, platform controls, or terms. Prefer official APIs and public RSS/Atom endpoints. Never commit cookies or tokens. Use GitHub Actions secrets for optional GITHUB_TOKEN.

## Next

1. Add an opt-in workflow that runs the adapter against a downloaded collector artifact and uploads separate review-only outputs.
2. Add a run manifest with artifact/run/adapter commit identifiers and output checksums.
3. Apply GitHub star/activity lanes and rate-limit-aware pacing.
4. Add a claim verification ledger with URL, retrieval date, evidence excerpt, reviewer and status.
5. Add canonical-source resolution for syndication.
6. Evaluate YouTube only through an appropriate official/public API strategy.
