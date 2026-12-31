# Collector-to-review artifact pipeline

## Purpose

The research review workflow turns a completed collector snapshot into a separate, source-preserving review artifact. It runs automatically after a successful main-branch **Nightly research collection** or **Topic research collection** workflow. It can also be run manually to reprocess a selected collector run ID.

## Run

**Automatic path:** a successful main-branch nightly or topic collector run triggers the review workflow and uploads `research-review-<review_run_id>`. Failed or cancelled collector runs do not trigger processing.

**Manual replay:** open **Actions → Research review bundle → Run workflow**, enter a successful collector run ID, and choose a candidate limit (default 500). Inspect the resulting review artifact.

The collector run must have an unexpired `research-snapshot-<collector_run_id>` artifact containing `data/research.sqlite3`. The workflow does not trigger collection or modify the collector artifact.

## Outputs

- `research_review_queue.md`: topic-grouped human review queue with original source links.
- `research_candidates.json`: normalized candidate records and provenance.
- `proposed_review_tasks.jsonl`: review task proposals; they are not executed.
- `summary.json`: count and topic distribution for the batch.
- `run_manifest.json`: collector run ID, adapter commit, source database SHA-256, candidate/topic counts, and SHA-256 checksums for each generated review file.

GitHub search-query provenance is retained in the source field separately from repository descriptions, so a query term cannot satisfy the standard AI-relevance gate or inflate evidence scoring. All records remain `candidate_unverified`. Collector discovery tiers and scores are lexical heuristics, not source-quality grades. Reviewers must inspect the primary source and record claim-level evidence before changing a candidate's review state.

## Security and failure boundaries

- Workflow permissions are limited to `contents: read` and `actions: read`.
- SQLite is opened with `mode=ro`; the adapter never writes to the source database.
- No model/API call, network request, repository write, automatic trust promotion, publication, or task execution occurs.
- Missing/expired artifacts or invalid run IDs fail the workflow rather than silently producing an empty review.
- Artifact retention is 14 days. Downloaded snapshots and review bundles are transient workflow artifacts, not a permanent research archive.

## Validation

The CLI is covered by unit tests using a temporary SQLite database. The earlier real-snapshot validation is documented in [RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md](RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md). A successful CI test does not prove that every future collector artifact is complete or that its claims are correct.
