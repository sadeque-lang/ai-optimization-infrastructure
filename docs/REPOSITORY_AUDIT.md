# Repository-wide audit — 2026-12-31

## Executive status

The repository is a useful staged foundation, not a fully deployed autonomous optimization platform. Core Python collection, basic tests, a Roblox starter template and a bounded OpenAI runner are present. Computer Vision is being added as a first-class track. No production game publishing, Steamworks integration, live Studio integration, GPU training, persistent VM or autonomous production deployment is verified.

## Findings

| Area | Finding | Severity | Status / action |
|---|---|---:|---|
| Scheduled collector | The previous workflow had `contents: write` and committed generated CSV/SQLite/digests directly to `main`. This bypassed review and mixed generated data with source changes. | High | Fixed on `workflow/research-collector`: read-only token and artifact-only output. PR required. |
| Repository quality CI | `cancel-in-progress: true` cancelled earlier checks during rapid branch commits. | Medium | Fixed on `workflow/repository-quality`: no cancellation of in-progress checks; 15-minute timeout. PR required. |
| Source provenance | All 39 inherited bundle rows are marked `not_independently_audited`; the bundle's "verified" label is not substantiated by the repository ledger. | High | Preserve as unaudited. Verification ledger has its own branch. |
| Collector evidence | Evidence score is keyword/host heuristic; it does not inspect paper methods, reproduce metrics, or verify authorship/claims. | High | Explicitly label as discovery triage only. |
| Collector resilience | No response-body size ceiling; HTTP-date Retry-After is not parsed; malformed URLs can abort a batch during normalization; source-level health is mostly warning logs. | Medium | Follow-up hardening required. |
| Collector coverage | RSS/Atom, arXiv and GitHub are implemented. YouTube and Instagram are deliberately disabled. No Steam sales API, Roblox analytics, Steamworks partner or Studio live adapter is implemented. | Medium | Keep unsupported lanes disabled and state this in dashboards. |
| OpenAI runner | Manual-only, allowlisted tools and artifact output; no arbitrary shell/network/credential reads or auto-commit. API authentication and hosted function-call success remain unverified. | Medium | Keep manual-only until a successful hosted test and artifact review. |
| API cost | Token ceiling is not a monetary budget. | Medium | Add billing alerts/explicit cost cap outside CI before recurring API work. |
| Roblox CI | Template build workflow is present and pinned; it validates JSON and builds a Rojo artifact. It does not test a live Studio session, DataStore or real multiplayer behavior. | Medium | Treat as template build only. |
| Steam | Playtest, networking and release docs are guidance. No App ID, partner integration, live lobby, Steam Playtest or SteamPipe build is configured. | Medium | Treat as design checklist, not integration. |
| Computer Vision | CV charter and collector query work are in dedicated branch. No dataset, trained model, GPU run or measured OBS gesture benchmark is committed. | Medium | Benchmark design is present; results pending. |
| Branch governance | Repository had no branch protection enabled; main is unprotected. | High | Configure required checks, PR review and no force-push in GitHub settings. Connector has not changed protection. |
| Secrets | Earlier API key was pasted into chat and treated as compromised. Current replacement secret cannot be read/verified through GitHub connector. | High | Rotate/revoke exposed key; use only GitHub Actions secret `OPENAI_API_KEY`. Never paste it into chat or repository. |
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
- Add coverage for malformed URLs, response-size bounds, HTTP-date Retry-After, rate-limit reset, corrupt feed and source-specific failures.

### OpenAI bounded runner
- Manual dispatch, read-only workflow token, restricted function tools and review artifact.
- No arbitrary shell, package installation, deployment, publishing, secret reads or commits.
- Hosted API run is not yet verified; no claim of live success.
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

P0: rotate exposed key; protect main with required checks; merge reviewed CI safety fixes.
P1: collector response-size/Retry-After/URL hardening; source-health report; independent audit of 39 legacy sources.
P1: hosted OpenAI smoke test with spend monitoring and artifact inspection.
P2: Roblox security/integration test harness and Steam multiplayer test harness.
P2: CV baseline dataset/metrics and OBS camera pipeline benchmark.
P3: unified dashboard and notifications after reliable data contracts exist.

## Verification boundaries

This audit inspects repository files, workflow definitions, branch metadata and recorded workflow statuses. It does not prove external service availability, model quality, game security, market forecasts, billing limits or successful hosted API execution. CI jobs observed queued/cancelled are not passing checks.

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
| OpenAI API | Not directly connected as a chat app; runner expects GitHub Actions secret | User reported secret creation, but secret value is not readable/verified. Previous pasted key must be considered compromised and revoked. |

These are connection/setup observations, not proof of a working end-to-end integration. No paid GPU, Vercel deployment, public Slack alert, or external data sync has been started.

### Immediate operational warning
A scheduled collector run on `main` (GitHub Actions run `52835436007`) was observed queued while the old main-branch workflow still had `contents: write` and a generated-data push step. The safer artifact-only workflow is proposed in PR #3 and is not yet merged. The available GitHub connection does not expose a workflow-cancel action. **Cancel run #52835436007 manually in Actions before it starts**, or accept that it may commit the generated collection snapshot to main. This is not a code-execution or secret-exfiltration finding; it is a governance/write-scope issue.


## Local Claude CLI runner review

`tools/overnight_runner.py` is a separate local runner and is not part of the hosted OpenAI workflow. It permits Claude Code Read/Write/Edit access within its repository context and selected Bash patterns. Unlike the OpenAI runner, it does not enforce a clean working tree, does not impose a hard global budget, and its default `$2.00` budget is per run (up to 12 runs by default, so a nominal maximum of $24 per invocation). It inherits the local process environment. Use only in a disposable/clean clone with secrets removed, review Claude Code permissions and set a strict budget/run cap. Do not run it unattended on a machine containing credentials or uncommitted user work until these controls are hardened.

## Documentation hygiene

The main README had a duplicated OpenAI runner link and a literal escaped newline in the rendered Markdown. This is corrected on the master governance branch. Version/README metadata should be updated together when the package version changes.
