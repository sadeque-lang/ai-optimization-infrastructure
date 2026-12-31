# Execution log — 2026-12-31

## Collector live run

- GitHub Actions run: 52877449348
- Branch: `run/collector-artifact-20261231` (one-off, branch-scoped workflow)
- Result: success; all 22 then-current tests passed before collection.
- Collection summary: 236 raw candidates discovered; 140 inserted after URL normalization, relevance filtering, tiering and SQLite deduplication.
- Output counts: 75 RSS/Atom records and 65 GitHub repository records.
- Batch counts: Batch 1 = 15; Batch 2 = 35; Batch 3 = 16; Batch 4 = 16; Batch 5 = 30; Batch 6 Computer Vision = 28.
- Outputs: `data/research.csv`, `data/research.sqlite3`, `reports/nightly_digest.md`, and `collection-run.log`.
- Artifact: [research-collection-52877449348](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877449348/artifacts/18292808191) (7-day retention).
- No files were committed to the repository. The workflow had `contents: read` and uploaded an artifact only.

The discovery score is heuristic triage, not independent verification. 236 discovered is not 236 accepted; 140 were inserted after configured filters and deduplication. No YouTube or Instagram collection was attempted because those adapters remain disabled.

## Collector smoke tests

- Run 52876663031: first dry-run discovered 96 raw candidates but surfaced malformed LangChain RSS, a stale vLLM feed URL and GitHub search HTTP 422 errors.
- PR #15 repaired the feed endpoints, added safe lexical XML sanitization and split GitHub topic queries into single-topic searches.
- Run 52877250425: second dry-run passed, discovered 236 raw candidates and emitted no feed/GitHub query warnings.

## OpenAI runner smoke test

- GitHub Actions run: 52877372438
- Model: `gpt-6-luna` (Responses API, function calling).
- Result: success; GitHub Actions secret authenticated; allowlisted `read_file` tool read `README.md`; model returned a two-bullet summary.
- Artifact: [openai-runner-smoke-52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438/artifacts/18293401739).
- Patch was empty; no repository file was changed.
- The initial `gpt-5-mini` attempt returned `model_not_found`; PR #16 updated the default to `gpt-6-luna`.
- The official manual workflow remains manual-only and was not directly dispatched through the available GitHub connection. This smoke test validates API authentication and the function-call path, not autonomous coding quality or the full 30-minute task loop.

## Governance and limitations

- Main remains unprotected as of the last confirmed audit; branch protection was not changed.
- No Hugging Face Jobs, persistent VM, GPU, paid compute or production deployment was started.
- Generated collection data remains an artifact, not a commit.
- Source audit is first-pass only: 39 rows have explicit statuses, but unsupported, secondary and pending claims remain.


## Workflow portal redesign — PR #37

- Replaced the previous field-guide UI with a full engineering portal: local Q&A search, architecture layers, workflow and deployment plans, research library, development timeline and documentation index.
- Added 19 new source records (ledger IDs 50–68), 15 trust-registry entries, and deployment/resource/portal architecture docs.
- PR #37 merged at `6a10fb01adeab88743b1d7e078c39dc8402ab153`.
- PR quality: [52902741110](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902741110) passed. Main quality: [52902879107](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879107) passed.
- Vercel preview: [52902741122](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902741122) succeeded. Production: [52902879117](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879117) succeeded; deployment `dpl_6KJoKgAGa7K5K2AX7n9xh3LvLDpu` READY and stable alias attached.
- Browser-level visual and accessibility checks remain pending; do not infer them from deployment readiness.


## Portal research refresh — 31 December 2026

- Branch: feat/portal-research-refresh-20261231.
- Added 11 unique videos, articles and repositories after checking the existing resource cards and ledger IDs 1–71.
- Added ledger records 72–82 and extended the trusted source registry.
- Portal Q&A expanded from 12 to 16 curated local answers. New shortcuts cover Headless Studio, Roblox coding harness, edge CV profiling and Agents SDK references.
- Research library expanded from 22 to 33 items (11 new cards). Q&A is static local matching; no user query is sent to an external LLM or backend.
- Roblox guide now documents Headless Studio MCP EAP boundaries. CV guide adds end-to-end target-hardware profiling and warns that EdgeFirst Profiler CLI license metadata is unresolved.
- All new sources remain metadata-checked only; no inherited verified status or implementation claim was promoted.
- PR #39 merged as `b29425dd5eb7dc4d9cde87bb0dc0adaaed05b19b`. PR quality [52904108202](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904108202) and Preview [52904106997](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904106997) passed; Preview deployment `dpl_8DcaSfTuUdyG5ycGaMwBAEvvK2pS` READY.
- Main quality [52904278729](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278729) and production deployment [52904278776](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278776) passed. Production deployment `dpl_iLwjAtHZBfV2zupcDrXZQqWutDsD` READY for commit `b29425dd5eb7dc4d9cde87bb0dc0adaaed05b19b`; stable alias attached.
- Authenticated HTTP smoke check returned 200 for production HTML and all three assets; the served portal data has 16 curated questions and 33 resource cards. Browser-level visual/keyboard/screen-reader testing remains outstanding.
