# Research Collector Adapter Status

Last reviewed: 2027-01-01

| Adapter | Status | Notes |
|---|---|---|
| RSS / Atom | Implemented | Per-feed batch labels and item caps; SQLite deduplication, atomic CSV export and Markdown digests. |
| arXiv API | Implemented | Public Atom API queries from config; failures are logged without stopping other sources. |
| GitHub repository search | Implemented; Batch 1 query corrected in PR | Public repository search API; optional GITHUB_TOKEN improves authenticated rate limits. Historical 422 cause confirmed: old workflow commit `3887525bd54485c77ff5b449b0c6517d5514b0c6` used qualifier-only OR expressions in batches 2–5; replaying all four exact queries returned HTTP 422. Current main already splits those four batches. The exact Batch 1 outcome in the historical run is not verifiable from retained request logs; replay of the configured mixed OR form returns HTTP 422. This PR splits it into three independent queries and tests that no configured query uses qualifier-only OR syntax. |
| Roblox / Steam topic discovery | Implemented; first hosted run passed | Dedicated path-filtered GitHub search completed on main run 53026904893: 68 raw candidates (30 Roblox/Luau, 38 Steam/co-op). Artifact 18355561960 uploaded successfully. PR #73 adds explicit filters for executor/cheating tools, employment listings, and Steam account/achievement automation; remaining rows are still unverified discovery candidates. |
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
- Four adapter unit-test scenarios passed in the local snapshot validation.

## Collector-to-review automation

- Manual workflow: `.github/workflows/research-review.yml`.
- CLI: `tools/research_review_adapter.py`.
- A successful main-branch collector run automatically triggers the workflow; a manual dispatch can replay any successful run with an unexpired snapshot artifact. The workflow downloads `research-snapshot-<run_id>`, runs the adapter, and uploads a separate `research-review-<review_run_id>` artifact.
- Permissions are limited to `contents: read` and `actions: read`; no repository writes or model/API calls.
- Output includes Markdown review queue, JSON candidates, JSONL proposed review tasks, a summary JSON, and a provenance manifest with source/output SHA-256 checksums.
- Unit coverage is in `tests/test_research_review_cli.py`.
- First hosted handoff attempt 53026996834 downloaded the topic snapshot and installed the project, then failed because tee opened reports/research-review/summary.json before the output directory existed. PR #73 adds mkdir -p reports/research-review before the adapter/tee pipeline. A successful review artifact is still pending a fresh collector run.

See [RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md](RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md) and [RESEARCH_REVIEW_PIPELINE.md](RESEARCH_REVIEW_PIPELINE.md).

## Evidence and safety

Evidence tiers and scores are lexical discovery heuristics, not source verification. They do not establish peer review, reproducibility, rights, or factual accuracy. They do not promote trust. Preserve source metadata and inspect claims before promoting them into the verified-source catalogue.

Do not bypass paywalls, logins, robots restrictions, platform controls, or terms. Prefer official APIs and public RSS/Atom endpoints. Never commit cookies or tokens. Use GitHub Actions secrets for optional GITHUB_TOKEN.

## Next

1. Re-run topic collection after PR #73 merges and verify both the filtered research snapshot and the review-bundle artifact.
2. Add a run manifest with artifact/run/adapter commit identifiers and output checksums.
3. Apply GitHub star/activity lanes and rate-limit-aware pacing.
4. Add a claim verification ledger with URL, retrieval date, evidence excerpt, reviewer and status.
5. Add canonical-source resolution for syndication.
6. Evaluate YouTube only through an appropriate official/public API strategy.


### GitHub query syntax regression

The query `topic:ai-agents OR topic:langgraph OR "context engineering"` was rejected by GitHub with HTTP 422 because logical operators apply to text terms, not topic qualifiers. Batch 1 now runs `topic:ai-agents`, `topic:langgraph`, and `"context engineering"` independently. The change is guarded by `test_github_config_splits_qualifier_or_query`; rerun the collector to verify the whole adapter, since prior logs did not preserve all four 422 request bodies.


### Confirmed historical GitHub 422 root cause

The scheduled run's four warnings were Batch 2 (Inference & Local Serving), Batch 3 (Training, Kernels & RL), Batch 4 (AI Coding & MCP), and Batch 5 (RAG, Evals & LLMOps). The exact config at the run's older commit used OR between topic qualifiers in each batch. Replaying all four exact queries returns HTTP 422 with GitHub's validation message that logical operators apply to text, not qualifiers. Current main already separates those queries. The retained historical logs do not establish Batch 1's actual response. A replay of the configured mixed OR form returns HTTP 422, so this PR splits it into three individual queries. A new collector run remains necessary to validate the full current workflow.
