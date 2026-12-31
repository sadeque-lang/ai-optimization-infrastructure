# Repository-wide audit — 2026-12-31

## Executive status

The repository is a useful staged foundation, not a fully deployed autonomous optimization platform. Core Python collection, basic tests, a Roblox starter template and a bounded OpenAI runner are present. Computer Vision is a first-class track (PR #5 merged); its models and benchmark metrics remain candidates until measured. No production game publishing, Steamworks integration, live Studio integration, GPU training, persistent VM or autonomous production deployment is verified.

## Findings

| Area | Finding | Severity | Status / action |
|---|---|---:|---|
| Scheduled collector | The previous workflow had `contents: write` and committed generated CSV/SQLite/digests directly to `main`. This bypassed review and mixed generated data with source changes. | High | Merged as PR #3 on main: read-only token and artifact-only output; no generated-data push. |
| Repository quality CI | `cancel-in-progress: true` cancelled earlier checks during rapid branch commits. | Medium | Merged as PR #4 on main: no cancellation of in-progress checks; 15-minute timeout. Post-merge quality run passed. |
| Source provenance | All 39 inherited bundle rows have first-pass statuses in `data/source_verification_ledger.csv`; several remain partial, secondary, unsupported or pending. The bundle's blanket "verified" label is not substantiated. | High | Preserve the distinctions and continue claim-level review. The ledger is present on main. |
| Collector evidence | Evidence score is keyword/host heuristic; it does not inspect paper methods, reproduce metrics, or verify authorship/claims. | High | Explicitly label as discovery triage only. |
| Collector resilience | PR #13 adds a configurable 5 MiB response ceiling, HTTP-date Retry-After parsing and per-item malformed-URL handling. Source-level health reporting and feed health summaries remain incomplete. | Medium | PR #13 merged; further health instrumentation pending. |
| Collector coverage | RSS/Atom, arXiv and GitHub are implemented. YouTube and Instagram are deliberately disabled. No Steam sales API, Roblox analytics, Steamworks partner or Studio live adapter is implemented. | Medium | Keep unsupported lanes disabled and state this in dashboards. |
| OpenAI runner | Manual-only, allowlisted tools and artifact output; no arbitrary shell/network/credential reads or auto-commit. A one-off hosted smoke passed with GPT-6 Luna: API authentication and the allowlisted read_file function call succeeded; no patch was produced. The official manual workflow was not directly dispatched; a separate one-off hosted smoke validated authentication and the read_file function-call path. | Medium | Keep manual-only; the bounded API smoke passed. A full coding-task execution through the official workflow remains pending. The official workflow remains manual-only. |
| API cost | Token ceiling is not a monetary budget. | Medium | Add billing alerts/explicit cost cap outside CI before recurring API work. |
| Roblox | Platform/security workflow audit is merged on main (PR #6). It does not test a live Studio session, DataStore or real multiplayer behavior. | Medium | Treat as documented workflow guidance only, not a game-specific security audit. |
| Steam | Playtest, networking and release docs are guidance. No App ID, partner integration, live lobby, Steam Playtest or SteamPipe build is configured. | Medium | Treat as design checklist, not integration. |
| Computer Vision | CV charter and collector query coverage are merged on main (PR #5). No dataset, trained model, GPU run or measured OBS gesture benchmark is committed. | Medium | Benchmark design is present; results pending. |
| Branch governance | Repository had no branch protection enabled; main is unprotected. | High | Configure required checks, PR review and no force-push in GitHub settings. Connector has not changed protection. |
| Secrets | Earlier API key was pasted into chat and treated as compromised. Current replacement secret cannot be read/verified through GitHub connector. User confirmed the previous key is revoked. | High | Keep replacement only in GitHub Actions secret `OPENAI_API_KEY`; verify with a manual bounded run. Never paste it into chat or repository. |
| Dependency governance | Python core has no runtime deps; OpenAI is optional. No lock file or automated dependency vulnerability/update policy. | Medium | Add lock/pinning only when dependencies are introduced; review transitive dependency risk. |
| Observability | Artifacts and logs exist, but no unified health dashboard or verified alert route is configured. | Medium | Add health summaries and failure notifications after pipeline reliability is stable. |

## Workflow-by-workflow audit

### Nightly research collector
- Schedule `0 20 * * *` UTC equals 02:00 Asia/Dhaka.
- Uses Python 3.12 and pinned action SHAs.
- Collector writes CSV/SQLite/digests; artifact retention and source-health summaries should be reviewed.
- Previous direct push to main is removed on the dedicated workflow branch.
- Network collection is still dependent on third-party feed availability and GitHub/arXiv rate limits.

### Repository quality
- Compile, unit tests and JSON syntax validation are present.
- Concurrency no longer cancels active jobs on the dedicated branch.
- PR #13 adds tests for malformed URLs, response-size bounds and HTTP-date Retry-After. Rate-limit reset, corrupt feed and source-specific health summaries remain follow-up work.

### OpenAI bounded runner
- Manual dispatch, read-only workflow token, restricted function tools and review artifact.
- No arbitrary shell, package installation, deployment, publishing, secret reads or commits.
- One-off hosted API smoke on GPT-6 Luna passed: authentication and the allowlisted read_file tool worked; no file patch was produced. The official manual workflow has not yet been directly dispatched.
- Usage token ceiling is not a dollar cap.

### Roblox template build
- Pinned setup-rokit action, JSON validation, Rojo build and artifact upload.
- Does not include Selene/StyLua/Luau type tests or live Studio integration.
- No production publish workflow.

### Steam and game data
- Documentation and benchmark task stubs exist.
- No live Steamworks or game telemetry adapter exists. Market analysis is secondary and sample-specific.

## Integration and acceptance policy

1. Work in a domain branch; avoid parallel unrelated changes in one branch.
2. Add a focused regression test and update relevant docs/data provenance.
3. Require compile, unit tests, config validation and domain-specific checks.
4. Store generated research and model outputs as artifacts first; promote reviewed snapshots through PR.
5. Require human approval for merge, publishing, paid compute, credential changes and destructive operations.
6. Update the master status register only from observable evidence.

## Prioritized next steps

P0: exposed key revoked (user-confirmed); protect main with required checks. CI safety PRs #3 and #4 are merged and main quality CI passed.
P1: collector response-size/Retry-After/URL hardening; source-health report; independent audit of 39 legacy sources.
P1: run a bounded real coding task through the official manual workflow; add external spend monitoring and inspect the resulting patch/check artifacts.
P2: Roblox security/integration test harness and Steam multiplayer test harness.
P2: CV baseline dataset/metrics and OBS camera pipeline benchmark.
P3: unified dashboard and notifications after reliable data contracts exist.

## Verification boundaries

This audit inspects repository files, workflow definitions, branch metadata and recorded workflow statuses. It includes one successful bounded OpenAI API/tool-call smoke and one successful artifact-only research collection; neither proves broader model quality, autonomous task reliability, game security, market forecasts or billing limits. CI jobs observed queued/cancelled are not passing checks.

## Connected service inventory

| Service | Observed state | Operational boundary |
|---|---|---|
| GitHub | Connected; repository and branches accessible | Main currently unprotected; no branch rules changed. |
| Hugging Face | Connected; account is not Pro | Prior HF Jobs attempt returned HTTP 402; no VM/job was created and no compute was consumed. |
| Dropbox | Connected | No production data sync or archive automation verified. |
| Notion | Connected; private control-center draft exists | No automatic sync pipeline verified. |
| Slack | Connected; workspace channels visible | No notification messages or alert routing configured. |
| Todoist | Connected; AI Optimization Infrastructure project/tasks created | Task tracking exists; no automated task sync verified. |
| Vercel | Connected; Hobby team, no project | No dashboard or app deployed. |
| Google Drive | Connector disabled by platform admin | Not available for current integration. |
| OpenAI API | Runner uses GitHub Actions secret; one GPT-6 Luna Responses API smoke succeeded | Secret value is not readable through the GitHub connector. The previous pasted key was revoked (user-confirmed); the replacement secret was accepted for the smoke test. Never paste it into chat or repository. |

These are connection/setup observations, not proof of a working end-to-end integration. No paid GPU, Vercel deployment, public Slack alert, or external data sync has been started.

### Collector safety state
The old scheduled collector run `52835436007` was cancelled. PR #13 was merged as `c6f1e76` and hardens response handling. PR #3 is merged on main. The current collector workflow uses `contents: read` and uploads generated outputs as artifacts; it does not commit or push generated data. The earlier warning is historical and no longer an active cancellation instruction.


## Local Claude CLI runner review

`tools/overnight_runner.py` is a separate local runner and is not part of the hosted OpenAI workflow. It permits Claude Code Read/Write/Edit access within its repository context and selected Bash patterns. Unlike the OpenAI runner, it does not enforce a clean working tree, does not impose a hard global budget, and its default `$2.00` budget is per run (up to 12 runs by default, so a nominal maximum of $24 per invocation). It inherits the local process environment. Use only in a disposable/clean clone with secrets removed, review Claude Code permissions and set a strict budget/run cap. Do not run it unattended on a machine containing credentials or uncommitted user work until these controls are hardened.

## Documentation hygiene

The main README had a duplicated OpenAI runner link and a literal escaped newline in the rendered Markdown. This is corrected on the master governance branch. Version/README metadata should be updated together when the package version changes.
