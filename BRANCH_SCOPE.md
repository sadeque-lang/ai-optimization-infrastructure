# Branch scope: research collector

Owner: Research ingestion workflow.

Owned paths: `.github/workflows/nightly-collector.yml`, `config.json`, `src/aiopt/collector.py`, collector tests, and collector operations docs.

Contract: collect public RSS/Atom, arXiv and GitHub metadata with bounded requests; deduplicate; emit CSV/SQLite/digests as reviewable artifacts. The scheduled workflow must not push generated data to `main`. Discovery tiers are heuristics, never source verification.

Integration: changes return to `main` through a reviewed PR after tests and config validation.