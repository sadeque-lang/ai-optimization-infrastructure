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

## Evidence and safety
Evidence tiers and scores are lexical discovery heuristics, not source verification. They do not establish peer review, reproducibility, rights, or factual accuracy. Preserve source metadata and inspect claims before promoting them into the verified-source catalogue.

Do not bypass paywalls, logins, robots restrictions, platform controls, or terms. Prefer official APIs and public RSS/Atom endpoints. Never commit cookies or tokens. Use GitHub Actions secrets for optional GITHUB_TOKEN.

## Next
1. Add opt-in live smoke tests (separate from PR CI) with conservative request limits.
2. Apply GitHub star/activity lanes and rate-limit-aware pacing.
3. Add a claim verification ledger with URL, retrieval date, evidence excerpt, reviewer and status.
4. Add canonical-source resolution for syndication.
5. Evaluate YouTube only through an appropriate official/public API strategy.
