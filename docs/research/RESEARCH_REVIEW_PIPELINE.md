# Collector-to-review artifact pipeline

## Purpose

The research review workflow turns a previously completed collector snapshot into a separate, source-preserving review artifact. It is intentionally manual and read-only: a person supplies the collector GitHub Actions run ID, the workflow downloads that run's `research-snapshot-<run_id>` artifact, and the adapter writes a Markdown queue, JSON candidate snapshot, and JSONL proposed review tasks.

## Run

1. Open **Actions → Research review bundle → Run workflow**.
2. Enter the run ID of a successful **Nightly research collection** run.
3. Keep the candidate limit at 500 unless a smaller review batch is desired.
4. Inspect the resulting `research-review-<review_run_id>` artifact.

The collector run must have an unexpired `research-snapshot-<collector_run_id>` artifact containing `data/research.sqlite3`. The workflow does not trigger collection or modify the collector artifact.

## Outputs

- `research_review_queue.md`: topic-grouped human review queue with original source links.
- `research_candidates.json`: normalized candidate records and provenance.
- `proposed_review_tasks.jsonl`: review task proposals; they are not executed.
- `summary.json`: count and topic distribution for the batch.
- `run_manifest.json`: collector run ID, adapter commit, source database SHA-256, candidate/topic counts, and SHA-256 checksums for each generated review file.

All records remain `candidate_unverified`. Collector discovery tiers and scores are lexical heuristics, not source-quality grades. Reviewers must inspect the primary source and record claim-level evidence before changing a candidate's review state.

## Security and failure boundaries

- Workflow permissions are limited to `contents: read` and `actions: read`.
- SQLite is opened with `mode=ro`; the adapter never writes to the source database.
- No model/API call, network request, repository write, automatic trust promotion, publication, or task execution occurs.
- Missing/expired artifacts or invalid run IDs fail the workflow rather than silently producing an empty review.
- Artifact retention is 14 days. Downloaded snapshots and review bundles are transient workflow artifacts, not a permanent research archive.

## Validation

The CLI is covered by unit tests using a temporary SQLite database. The earlier real-snapshot validation is documented in [RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md](RESEARCH_ADAPTER_SNAPSHOT_VALIDATION_2026-12-31.md). A successful CI test does not prove that every future collector artifact is complete or that its claims are correct.
