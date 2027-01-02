# Current repository audit — 2 January 2027

The fresh repository-wide audit and current evidence ledger are maintained in [Full project audit](../operations/FULL_PROJECT_AUDIT_2027-01-02.md). This file's original 31 December 2026 assessment is retained below as a historical baseline; do not use its old run IDs or status statements as current.

## Current baseline

- Main baseline at audit start: `77291da7bb6d66f66c07827711c6a91875a136b9`; protected `main`; 241 tracked tree entries.
- Main quality CI passed: [53289154482](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53289154482).
- Production deployment READY: `dpl_5KH5k3Nyb6m982E7bKGh5qWkxun4`, website source commit `9227d55c99e4756126bd7041fed2441bd7df1137`.
- Latest observed scheduled AI collector and automatic review handoff passed: [53195616730](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195616730) and [53195783455](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195783455).
- Roblox/Steam topic discovery remains at 54 unverified candidates from the previous verified snapshot; no fresh 2 January topic run was found in the inspected recent Actions window.
- Open stale PRs #157 and #160 were closed as superseded; their branches remain preserved.
- Context compaction is being reduced from every 15 minutes to weekly Sunday 21:00 UTC, with relevant documentation pushes and manual dispatch retained.
- Full hosted OpenAI coding, real CV baseline, Roblox runtime, Steam partner integration and browser-level website QA remain unverified.

---

# Historical repository-wide audit — 31 December 2026

## Executive status

The repository is a governed, staged AI-automation foundation, not a fully autonomous production platform. Main has required CI and an active ruleset. The collector and collector-to-review artifact pipeline are implemented, the OpenAI runner has bounded tool and patch controls, and the public field guide has a production deployment. Important end-to-end behavior remains unverified: the first scheduled collector-to-review handoff, a complete hosted OpenAI coding task, measured Computer Vision baselines, and live Roblox/Steam integrations.

**Current main snapshot after PR #45:** `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`.

## Current verified state

| Area | Current evidence | Boundary / remaining work |
|---|---|---|
| Main governance | Active repository ruleset #30948594 targets the default branch. It requires PRs, successful `python-tests`, resolved review threads, blocks deletion and non-fast-forward updates, and has no bypass actors. | Required approving reviews are set to zero. Continue merging only after required checks pass. |
| Repository quality | PR #39 required check [52904108202](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904108202) and post-merge main quality [52904278729](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278729) passed. Earlier PR #31–#38 checks are recorded in project history. | CI success validates configured checks, not external service behavior or model quality. |
| Source verification ledger | PR #32 repaired the seven-column schema; PR #37 added IDs 50–68 and PR #39 added IDs 72–82. The current ledger has 82 data rows, each with exactly seven columns. | Schema validity and source existence do not independently verify every underlying technical claim. New records preserve source/claim limitations. |
| Research collector | RSS/Atom, arXiv and GitHub repository search are implemented. A real artifact-only run (52877449348) produced a SQLite snapshot with 140 rows. A later scheduled run retry (52835436007, attempt 2) completed collection and uploaded a 43-row CSV/SQLite/digest artifact, but its final commit/push step failed because that older workflow revision attempted to push from an out-of-date checkout. The current `main` workflow is artifact-only and has no commit/push step. | Discovery scores are heuristics, not verification. YouTube/Instagram are not implemented. No recurring scheduled execution has been observed in the inspected Actions history. |
| Collector → review handoff | PR #29 added the deterministic adapter and review artifact; PR #30 added automatic `workflow_run` triggering after successful main-branch nightly collection. Manual replay remains available. | No scheduled collector run or automatic review workflow run was found in the current Actions history. The first hosted end-to-end handoff remains unverified. |
| OpenAI runner | PR #31 integrates the shared `TaskSpec`, explicit tool allowlist, write scope limited to `src/`, `tests/`, and `docs/`, sensitive-file read/patch rejection, and regression tests. It still writes review artifacts only. | A one-off API/tool-call smoke passed, but the official workflow has not completed a full coding task. PR #34 merged the mandatory successful full-test check after the final patch. The TaskSpec budget field is metadata, not a USD cap. |
| Claude CLI runner | `tools/overnight_runner.py` is a local CLI queue runner with a per-run budget and a process lock. | It is not a hosted service and does not yet share the same enforced task contract or patch-scope controls as the OpenAI runner. Do not run it unattended in a credential-bearing or unclean working tree. |
| Computer Vision | Research coverage and evaluation guidance exist. | No committed dataset/split, measured model baseline, FPS/p95 latency, memory or dropped-frame result is claimed. |
| Roblox | Starter template and CI build path exist; security and release guidance is documented. | No live Studio, multiplayer, DataStore or production publishing integration is verified. |
| Steam/co-op | Networking, playtest and release guidance exists. | No live Steamworks partner integration, App ID, SteamPipe or public release automation is configured. |
| Production field guide | PR #37 production deployment `dpl_6KJoKgAGa7K5K2AX7n9xh3LvLDpu` reached READY for main commit `6a10fb01adeab88743b1d7e078c39dc8402ab153` and stable alias https://ai-optimization-field-guide.vercel.app. | Portal includes local curated Q&A, architecture, workflow/deployment plans, research, development logs and searchable docs. READY metadata does not replace browser-level UX/accessibility verification. |

## Workflow-by-workflow audit

### Nightly research collector

- Schedule: `0 20 * * *` UTC (02:00 Asia/Dhaka).
- Uses Python 3.12 and pinned GitHub Actions.
- Uses read-only repository permissions and uploads generated CSV/SQLite/report files as artifacts.
- Scheduled run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, completed the collection and artifact-upload steps but failed at a legacy commit/push step. The run used older workflow commit `3887525bd54485c77ff5b449b0c6517d5514b0c6`; its push was rejected because `main` had advanced to `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`. Current `main` has removed the write-back step and uploads artifacts only. One retry is not proof of recurring reliability.
- Third-party feed availability, GitHub/arXiv rate limits and source-health visibility remain operational dependencies.

### Research review bundle

- `.github/workflows/research-review.yml` listens for completion of **Nightly research collection** on `main`.
- It runs only after a successful main-branch collector run; failed/cancelled collector runs are gated out.
- It downloads the collector snapshot as data, executes the deterministic adapter and uploads a review-only artifact.
- Permissions are `contents: read` and `actions: read`.
- It does not call a model, modify the collector database, write to the repository, publish claims or promote source trust.
- The first automatic hosted handoff remains pending until a scheduled collector run and its review artifact are observed and checked.

### OpenAI bounded runner

- Manual GitHub Actions workflow; uses the repository secret `OPENAI_API_KEY`.
- Exposes only `read_file`, `apply_patch`, fixed checks (`compile`, `tests`, `json-config`) and `git_diff`.
- Patch scope is `src/`, `tests/`, and `docs/`; workflow/dependency-policy paths and common credential files are blocked.
- Limits include six model turns, 12 tool calls, 1,500 output tokens per response, 30,000 reported total tokens, and a 30-minute GitHub job timeout.
- No auto-commit, push, merge, deploy, publish or approval.
- PR #34 merged after required CI passed; the full test suite must now pass after the final applied patch before a review-ready response is returned.
- Token limits do not guarantee a USD spending cap. Monitor API usage/billing separately.

### Claude CLI overnight runner

- Local-only process requiring an authenticated Claude Code CLI and a host that remains powered on.
- The default per-run budget is USD 2.00 and default run count is 12; nominal maximum is USD 24 per invocation.
- It has a process lock but no hard global budget or equivalent enforced path scope.
- Keep it disabled on credential-bearing or unclean workspaces until it is integrated with the shared task contract and independently reviewed.

### Roblox, Steam and Computer Vision

- Roblox CI validates/builds the starter scaffold; it does not validate a live Studio session or publish a game.
- Steam documentation is not evidence of a Steamworks integration.
- Computer Vision must not claim a baseline until dataset/split, model, preprocessing, runtime/hardware, quality metrics and throughput/latency/memory are recorded.

## Repository hygiene and governance

- PR #31 merged OpenAI runner task-contract and write-scope hardening.
- PR #32 merged the source-ledger schema repair.
- PR #33 updated the project history and corrected stale status claims.
- Stale PR #18 was closed as superseded by #32. Stale PR #19 was closed because its docs are already present on main and its root-level prototype site files are not part of the current `website/` deployment root.
- No direct-to-main writes should be used. The active ruleset is authoritative; the old statement that main is unprotected is obsolete.

## Prioritized next steps

1. Observe and verify the first scheduled collector run and automatic review bundle; inspect artifact contents, manifest checksums and read-only database behavior.
2. Execute one bounded hosted OpenAI coding task and inspect its patch, test output and artifact before describing the runner as operational.
3. Integrate the Claude CLI runner with the shared TaskSpec and enforce clean-worktree, path-scope, time, retry and budget boundaries.
4. Establish a Computer Vision baseline with a fixed dataset/split, model and runtime; record quality, FPS, p95 latency, memory and dropped frames.
5. Expand Roblox/Steam only when isolated test environments and real platform credentials/sandboxes are available.
6. Add failure-derived evaluations and observability after the data contracts are stable.

## Verification boundaries

This audit is based on repository files, branch/ruleset metadata, and observed GitHub Actions/Vercel run records. It does not claim local full-suite execution, scheduled collector execution, first automatic review handoff, full hosted coding-task success, measured CV performance, live game integrations, or guaranteed API spend. An artifact existing is not the same as its content being reviewed; a workflow definition is not proof of a completed run; a deployment marked READY is not a browser-level UX audit.


## Portal release update — 31 December 2026

PR #37 redesigned and deployed the public site as a full Workflow engineering portal. Its static Q&A and search are local curated matching, not a live LLM service. The resource catalog adds 19 entries, ledger IDs 50–68. Main quality run [52902879107](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879107) and production deployment run [52902879117](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52902879117) passed; deployment `dpl_6KJoKgAGa7K5K2AX7n9xh3LvLDpu` is READY. Browser-level accessibility and interaction testing is still pending because the preview is protected and the available public web reader could not retrieve the production page.


## Portal research refresh and production deployment — 31 December 2026

PR #39 merged as `b29425dd5eb7dc4d9cde87bb0dc0adaaed05b19b`. The portal now includes 16 curated Q&A responses, 33 searchable research resources and four new query shortcuts. Research ledger IDs 72–82 add four videos, four articles/documentation pages and three repositories. Source records remain metadata-checked, not claim-verified.

PR quality [52904108202](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904108202), Preview [52904106997](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904106997), main quality [52904278729](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278729) and production deployment [52904278776](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278776) passed. Production deployment `dpl_iLwjAtHZBfV2zupcDrXZQqWutDsD` is READY and attached to https://ai-optimization-field-guide.vercel.app. Authenticated HTTP checks returned 200 for the page and all three assets and confirmed 16 questions / 33 resources in served data. This does not constitute a complete visual/accessibility audit.


## Scheduled collector retry — 31 December 2026

Run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, ran commit `3887525bd54485c77ff5b449b0c6517d5514b0c6`. Validation and all 18 unit tests passed. Collection completed with 80 discovered candidates and 43 inserted records; the artifact [research-snapshot-52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007/artifacts/18347442127) was uploaded (CSV, SQLite and Markdown digest; 49,231 bytes; SHA-256 `721c5f3cdb2f27606e316a9436d2c043aa9d6b52b8863ad2017e08ce39b4e1e2`). The CSV contains 43 RSS/Atom rows: 36 arXiv, 3 Hugging Face Blog, 3 PyTorch Blog, 1 Simon Willison Weblog. The collector logged a malformed LangChain feed, a vLLM feed 404, and four GitHub search batches returning HTTP 422. The final `git push` failed with non-fast-forward because `main` had advanced after this older run checked out its SHA. This is not evidence of a current-main write-back defect: current `main` workflow is artifact-only with `contents: read`. The scheduled collection and artifact path worked for this attempt, but the full job concluded failure and recurring reliability / review handoff remain unproven.

## OpenAI runner evidence correction

The prior hosted smoke run [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438) authenticated and completed an allowlisted `read_file` call, as recorded in `docs/operations/EXECUTION_LOG_2026-12-31.md`. The correct boundary is: API authentication and a single read-only tool-call smoke are proven; a full coding task through the official workflow, with a reviewed patch and acceptance evidence, remains unproven.
