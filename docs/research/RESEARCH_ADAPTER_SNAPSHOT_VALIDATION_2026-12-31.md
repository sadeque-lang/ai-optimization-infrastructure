# Research Adapter — Real Collector Snapshot Validation

**Date:** 2026-12-31  
**Repository:** `sadeque-lang/ai-optimization-infrastructure`  
**Collector workflow run:** [52877449348](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877449348)  
**Artifact:** `research-collection-52877449348` (artifact ID `18292808191`)

## Scope

The deterministic research adapter was exercised against the SQLite database from a real, successful collector artifact rather than only the synthetic fixture used by unit tests. The artifact was downloaded and extracted locally. The adapter read the database in SQLite read-only mode and wrote review artifacts to a separate output directory.

This validates the adapter's deterministic snapshot-processing path. It does **not** verify the truth of candidate claims, prove recurring collection, or authorize any candidate for publication.

## Results

| Check | Result |
|---|---:|
| Collector DB rows before | 140 |
| Candidates loaded | 140 |
| Collector DB rows after | 140 |
| Database SHA-256 unchanged | Yes |
| Review queue Markdown | 116,227 bytes |
| Candidate JSON | 141,323 bytes |
| Proposed task JSONL | 90,492 bytes |

### Topic routing

| Topic | Candidates |
|---|---:|
| AI research | 106 |
| Computer Vision | 28 |
| Platform / DevOps | 4 |
| Steam / co-op | 2 |
| Roblox | 0 |
| **Total** | **140** |

All 140 records remain `candidate_unverified`. Topic routing is deterministic keyword classification, not a claim that the record is relevant, accurate, primary, or high quality.

## Safety and integrity checks

- Input database opened using SQLite `mode=ro`.
- Row count remained 140.
- SHA-256 of the SQLite file was identical before and after processing.
- Output files were written outside the collector database.
- Proposed follow-up tasks have empty `allowed_tools`, a narrow review write scope, and `approval_required=true`.
- No source trust promotion, external publishing, API/model call, or repository data commit occurred.

## Test evidence

The four research-adapter unit-test scenarios were exercised locally against the repository adapter logic and passed:

1. Deterministic topic classification.
2. Read-only loading and URL normalization.
3. Provenance preservation and approval-gated task proposals.
4. Creation of all three review artifacts.

The repository's full GitHub Actions quality workflow was not run as part of this local snapshot validation. The PR CI run remains the authoritative integrated repository check.

## Output artifacts

Generated locally (not committed as research data):

- `research_review_queue.md`
- `research_candidates.json`
- `proposed_review_tasks.jsonl`

## Next actions

1. Add an opt-in workflow job that downloads the latest successful collector artifact and runs this adapter in a separate job.
2. Upload the three review outputs as a separate, expiring Actions artifact; never push generated candidates directly to `main`.
3. Add a stable run manifest with source artifact ID, collector run ID, adapter commit SHA, counts, and output checksums.
4. Review the 140 candidates by source and topic; keep every record unverified until a human checks the canonical source and supported claim.
5. Improve topic classification coverage only after measuring false positives and false negatives on a labelled sample.
