# Operational baseline audit — 31 December 2026

**Repository:** `sadeque-lang/ai-optimization-infrastructure`  
**Audit target:** `main`  
**Audit method:** read-only inspection of GitHub repository metadata, active rulesets, workflow definitions, recent Actions runs, pull requests, and selected source/configuration files.  
**Purpose:** reconcile the project plan with current observable repository state before further implementation.

## Executive result

The repository is active and has a meaningful governance/CI foundation. The latest recorded main-branch quality and Vercel deployment runs succeeded. The main branch has an active ruleset requiring pull requests, a successful `python-tests` check, resolved review threads, and protection against deletion/non-fast-forward updates.

However, the operational baseline is not yet equivalent to a continuously running automation platform:

- The nightly collector workflow is enabled and scheduled. Scheduled run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), retry attempt 2, completed collection and artifact upload but the overall job failed in a legacy commit/push step because its checkout was behind `main`.
- A separate one-off artifact-only collector run [52877449348](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877449348) succeeded. This is useful execution evidence, but it does not establish that the current nightly workflow is completing on schedule.
- The research-review workflow is configured to run after a successful main-branch collector run and can also be manually dispatched. The scheduled collector-to-review handoff is not established by the currently inspected run evidence.
- The OpenAI bounded runner is enabled but has only a `workflow_dispatch` trigger. A prior hosted smoke run [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438) authenticated and completed an allowlisted `read_file` call; a full coding task and reviewed patch remain unproven.
- The Roblox workflow builds and uploads a Rojo place artifact; it does not publish to Roblox.
- The Vercel workflow is configured for website changes and main-branch production deployment. The latest main deployment run succeeded, but this is not evidence that collector, OpenAI, Roblox, or Steam domain workflows are operational.
- Main ruleset requires zero approving reviews. CI and PR-thread resolution are enforced, but an approving human review is not currently required by the ruleset.
- Branch-protection endpoint inspection was denied by the GitHub integration (403). The active repository ruleset itself was readable and provides the governance evidence recorded below.

## Evidence snapshot

### Repository

- Repository: `sadeque-lang/ai-optimization-infrastructure`
- Default branch: `main`
- Visibility: public
- Repository permissions available to the connected integration: admin, maintain, pull, push, triage.
- Current main ruleset: ID `30948594`, name `main`, enforcement `active`.
- A separate ruleset named `Deletion` (ID `30927529`) is disabled.

### Main ruleset

The active ruleset targets the default branch and contains:

- pull request requirement;
- required status check `python-tests`;
- required review-thread resolution;
- deletion protection;
- non-fast-forward update protection;
- no bypass actors;
- zero required approving reviews;
- merge methods allowed: merge, squash, rebase.

The ruleset was read directly from GitHub. The dedicated branch-protection endpoint returned 403 to the connected integration; do not infer additional classic branch-protection settings from that unavailable endpoint.

### Recent CI and deployment

The most recent inspected main-branch release evidence:

| Run | Workflow | Result | Commit |
|---|---|---|---|
| [53006980844](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53006980844) | Repository quality | success | `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31` |
| [53006980852](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53006980852) | Vercel deployment | success | `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31` |

PR #44 and #45 are merged. The recent PR list contains no open PRs at the time of this audit.

### Workflow inventory

| Workflow | Trigger / configuration observed | Current evidence / boundary |
|---|---|---|
| `nightly-collector.yml` | Daily schedule at 20:00 UTC (02:00 Asia/Dhaka), plus manual dispatch | Enabled. The inspected scheduled run #52835436007 was cancelled. |
| `research-review.yml` | Successful main-branch collector completion, plus manual dispatch | Review-only artifact pipeline; successful scheduled handoff not established by inspected evidence. |
| `openai-runner.yml` | Manual dispatch only | Enabled; no completed hosted run established in inspected recent evidence. |
| `quality.yml` | Push, pull request, manual dispatch | Latest inspected main run succeeded. Includes Python tests, JSON validation, JS syntax, portal data/link checks. |
| `roblox-quality.yml` | Roblox template changes, pull request, manual dispatch | Builds a Rojo place and uploads an artifact; no Roblox publishing. |
| `vercel-deploy.yml` | Website changes, pull request, main push, manual dispatch | Latest inspected main production deployment succeeded. |

### Collector configuration

The retried scheduled run's collector discovered 80 candidates and inserted 43. Its uploaded artifact contains 43 RSS/Atom rows: 36 arXiv, 3 Hugging Face Blog, 3 PyTorch Blog and 1 Simon Willison Weblog. It logged a malformed LangChain feed, a vLLM HTTP 404 and four GitHub search batches returning HTTP 422. The artifact is available at [run 52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007) (artifact ID `18347442127`).

The final legacy commit/push step attempted to write from workflow commit `3887525bd54485c77ff5b449b0c6517d5514b0c6` after main had advanced to `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`; the push was rejected as non-fast-forward. The current main workflow is artifact-only and has `contents: read`, so no force-push or write-back fix is warranted.

The current `config.json` enables:

- six RSS/Atom blog feeds;
- arXiv queries across six research batches;
- GitHub repository search across six research batches, including Computer Vision;
- network timeout, retry and response-size limits.

YouTube and Instagram are explicitly disabled. The collector uses heuristic relevance/evidence tiers for triage; these are not verification grades. The scheduled workflow uploads CSV, SQLite and report artifacts rather than committing generated research data to main.

The collector implementation has URL normalization, blocked-domain filtering, deduplication, atomic CSV export and digest generation. The workflow runs compile checks, unit tests and JSON validation before collection.

### OpenAI runner boundary

The workflow:

- is manually triggered;
- reads `OPENAI_API_KEY` from GitHub Actions secrets;
- passes a model identifier through `OPENAI_MODEL`;
- creates a review artifact containing a proposed patch and status;
- does not commit, merge or deploy its proposed changes.

The workflow file currently sets `OPENAI_MODEL: gpt-6-luna`. This audit has not established that the configured model identifier is currently accepted by the API, because no successful hosted runner execution was inspected. Validate the model against the current provider API before relying on the workflow. Do not expose or print secret values.

### Repository structure and worktree hygiene

The default branch includes the core project areas: `.codex`, `.github`, `benchmarks`, `data`, `docs`, `evaluation`, `src`, `templates`, `tests`, `tools`, and `website`.

The repository currently has numerous long-lived feature, research, workflow, and run branches. This is not itself a defect, and no branch was deleted. A later branch inventory should classify merged/stale branches and recommend safe cleanup only after checking each branch's PR and unique commits.

## Risks and follow-up actions

### P0 — verify current collector execution

1. Inspect why scheduled run #52835436007 was cancelled using the full run/job logs if available.
2. Run a controlled manual collection through the GitHub Actions UI or an authorized workflow-dispatch integration.
3. Confirm the resulting artifact contains the expected CSV, SQLite database and digest.
4. Confirm deduplication and review-bundle handoff using actual artifacts and workflow run IDs.
5. Observe multiple scheduled cycles before describing nightly collection as operational.

### P0 — verify OpenAI runner compatibility and safety

1. Check the configured model ID against the current OpenAI API model availability.
2. Confirm the `OPENAI_API_KEY` secret exists without revealing its value; rotate if exposure is suspected.
3. Execute one small, bounded manual task.
4. Inspect the patch artifact, usage ledger, test evidence and failure behavior.
5. Keep human review as a hard boundary; do not auto-merge runner output.

### P1 — governance

1. Decide whether the active main ruleset should require at least one approving review. Current evidence shows zero required approvals.
2. Keep required CI and resolved review threads.
3. Recheck classic branch protection when an integration with the required administration scope is available.

### P1 — domain vertical slices

1. Roblox: verify the template build artifact and add Studio/manual acceptance checks for platform behavior. Do not claim publishing automation.
2. Steam: define the permitted public metadata sources and measurable discovery criteria; no live Steam automation is established by this audit.
3. Computer Vision: build a representative task/evaluation set and measure a baseline before selecting models or deployment infrastructure.

### P2 — observability and branch cleanup

1. Record run IDs, source counts, accepted counts, warnings, artifact IDs, duration and cost.
2. Track collector success rate and review-handoff success separately.
3. Compare OpenAI runner task quality, token usage, latency and human correction rate against a single-agent baseline.
4. Inventory stale branches and propose a deletion list; do not delete without review.

## Status matrix

| Capability | Status from inspected evidence |
|---|---|
| Repository / main ruleset | Implemented; active ruleset verified |
| Quality CI | Implemented; latest inspected main run succeeded |
| Vercel deployment | Implemented; latest inspected main deployment succeeded |
| Collector adapters and configuration | Implemented; one earlier artifact-only run succeeded |
| Current nightly collector | Enabled/scheduled; latest inspected scheduled run cancelled |
| Collector-to-review scheduled handoff | Configured; not yet proven by inspected scheduled evidence |
| OpenAI runner | Implemented and enabled for manual dispatch; hosted API authentication and one allowlisted read-only tool-call smoke passed; full coding task and reviewed patch remain unproven |
| Roblox template CI | Implemented; publishing not included |
| Roblox end-to-end development automation | Not established |
| Steam/friendslop end-to-end automation | Not established |
| Computer Vision measured baseline | Not established |
| Measured token/cost savings | Not established |

## Audit conclusion

The project has a solid foundation and recent successful CI/portal releases. The next engineering work should focus on proving and hardening the collector and OpenAI runner execution paths—not adding more orchestration layers. A successful website deployment or a configured workflow must not be treated as proof of domain automation.

This audit is a point-in-time operational snapshot. Update it only when new run IDs, artifacts, test outputs, or production behavior provide stronger evidence.


## Retry evidence and corrected boundaries — 31 December 2026

Run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, passed validation (18 tests), install, collection and artifact upload. It discovered 80 candidates and inserted 43. Artifact ID `18347442127` contains CSV, SQLite and digest. Four GitHub search batches returned HTTP 422; LangChain XML parsing failed; vLLM feed returned 404. The final commit/push step failed because the run checked out old commit `3887525bd54485c77ff5b449b0c6517d5514b0c6` and main had advanced to `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`. Current main workflow is artifact-only. This one attempt does not establish multiple successful scheduled cycles or automatic review handoff.

The OpenAI runner had a prior successful hosted smoke [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438): authentication and one allowlisted `read_file` tool call succeeded. The complete coding-task workflow and reviewed patch acceptance remain unproven.
