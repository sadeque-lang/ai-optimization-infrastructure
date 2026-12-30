# AI Optimization Master Playbook
Version: 2026-12-31. Status: active blueprint; implementation status is tracked in README and CI.

This playbook extends the user's original AI Optimization Master Bundle. The original 39-source catalogue and collector v2 remain historical inputs, not automatically verified truth. Quantitative claims must be rechecked against primary sources and reproducible benchmarks before adoption. Collector evidence tiers are heuristic discovery priorities, not verification grades.

## Operating principles
1. Evidence before hype: record source type, date, methodology, reproducibility and confidence.
2. Deterministic workflows before autonomous loops.
3. Optimize against measured task quality, latency, throughput, cost and failure rate.
4. Keep changes small, tested, reviewable and reversible.
5. Never commit secrets or allow unreviewed production publishing, destructive operations or spending.

## Six-layer AI infrastructure
1. Inference routing: capability-aware routing across hosted/local models; benchmark TTFT, tokens/s, concurrency, VRAM, cost and quality. Evaluate vLLM, SGLang and llama.cpp rather than assuming one winner.
2. Retrieval: hybrid dense + BM25 retrieval, metadata filters, reranking, source attribution and retrieval-specific evaluations.
3. Orchestration/context: deterministic state machines, checkpointing, bounded retries, context budgets, externalized tool output and explicit human approval gates.
4. Coding automation: repository instructions, isolated branches/worktrees, test-first patches, format/lint/type/build gates and independent verification.
5. Optimization: prompt compilation/fine-tuning only after a stable baseline and representative evaluation set exist.
6. Observability/evaluation: trace inputs/outputs/tool calls, latency, token/cost, failure classes and user outcomes; gate releases on regression tests.

## Roblox game development
Recommended starting point: Roblox Studio + Luau, partially managed Rojo workflow (Git owns scripts/config; Studio owns place assets and collaboration). Pin tools with Rokit; use Wally for packages, Lune for automation where suitable, StyLua and Selene for code quality, Luau Language Server for editor feedback. Build .rbxl artifacts with Rojo in CI. Add Studio integration tests for platform APIs and multiplayer behavior. Keep production publishing manual until release permissions, rollback and validation are proven.

Security architecture: server-authoritative economy, inventory, rewards, damage and progression. Treat every client remote payload as untrusted; validate type, bounds, ownership, rate and state transitions server-side. Test persistence idempotency, reconnects, exploit resistance, mobile controls and low-end performance.

## Steam co-op / friendslop development
Choose Unity, Godot or Unreal only after a short prototype spike; don't build multi-engine abstractions prematurely. Prototype one social loop: clear shared objective, escalating pressure, funny failure/recovery and quick rematch. Use greybox art first. Test with people outside the team; measure time-to-first-fun, onboarding confusion, rematch intent, session length, disconnects and memorable moments.

Steam checklist: Steamworks setup; lobby/invite/join flow; networking and reconnect behavior; controller/input; crash reporting; cloud saves only if needed; Steam Playtest; Remote Play Together where local multiplayer/shared-screen design fits. Remote Play Together streams the host's local game to invited friends; it is not dedicated online multiplayer. Build store page, demo and short gameplay trailer when the hook is clear. Do not assume virality or low competition guarantees sales.

## AI-assisted game production
Use AI for concept variations, design docs, code patches, test scaffolds, asset placeholders, bug triage and marketing drafts. Require tests for code, license review for assets, human review for design and human playtesting for fun. Agents may create issue drafts and candidate patches; they must not silently publish, spend or close bugs without verification.

## Game development automation backlog
- P0: pinned toolchain, repo template, CI format/lint/type/test/build, secret scanning.
- P1: headless smoke tests, save/load tests, deterministic replay, multiplayer disconnect/reconnect tests, artifact retention.
- P2: asset validation, performance budgets, playtest feedback ingestion, release candidate packaging.
- Release: separate protected workflow with manual approval; no automatic public release.

## Quick commands
/architect [use-case]: map workflow to six AI layers.
/audit [repo]: inspect reliability, context, tests, security and performance.
/deploy-collector: configure research collector.
/build-eval [task]: create outcome-graded regression suite.
/expand [topic]: research and deduplicate evidence-backed sources.
/roblox-audit [repo]: audit Rojo, Luau, remotes, persistence and CI.
/game-prototype [concept]: create a one-week vertical-slice plan.
/steam-coop-audit [repo]: inspect multiplayer and Steam readiness.
/friendslop-research [angle]: update market/design research with evidence labels.
/game-ci [engine]: design protected CI for chosen engine.

## Research register
Official / primary workflow references:
- Roblox Rojo: https://create.roblox.com/docs/projects/rojo
- Roblox file-based workflows: https://create.roblox.com/docs/projects/file-based-workflows
- Roblox fully managed Rojo: https://create.roblox.com/docs/projects/rojo/fully-managed
- Roblox third-party tools: https://create.roblox.com/docs/projects/external-tools
- Roblox developer onboarding: https://create.roblox.com/docs/onboarding/developers
- Roblox Foreman: https://github.com/Roblox/foreman
- Steam Remote Play: https://partner.steamgames.com/doc/features/remoteplay
- GameCI: https://game.ci/docs/github/getting-started/

Secondary market research (not audited primary sales data):
- Solarsuit Games, Friendslop: turning virality into sales (2026-10-28): https://analytics.solarsuit.games/posts/friendslop-virality-to-sales
- How To Market A Game, Is Friendslop saturated? (2026-07-30): https://howtomarketagame.com/2026/07/30/is-friendslop-saturated/
- AppMagic, Friendslop Happened: https://appmagic.rocks/blog/friendslop-steam-games-2025

## Evidence labels
- Primary/official: platform documentation, source repositories, SDK docs, peer-reviewed papers and reproducible benchmarks.
- Secondary: analyst reports and interviews; check methods and sampling.
- Anecdotal: community posts and unreplicated claims; discovery only.
- Unverified: not yet opened or reproduced. Never mark a source verified merely because it was collected.

## Guardrails
No secrets in Git. No automatic game publishing, SteamPipe uploads, account permission changes, destructive repo actions, paid cloud spend or public release without explicit approval. Keep original source data intact and annotate corrections rather than silently rewriting history.


## 2026-12-31 research addendum: direct editor automation and multiplayer validation

### Roblox Studio AI automation
Roblox Studio includes a local MCP server that can let connected AI clients inspect the DataModel, read/search scripts, apply multi-edits, run Luau and test in Play mode. This is the highest-leverage automation bridge for editor tasks, but it can modify any place the connected Studio session can open. Connect only trusted clients, keep source control as the recovery point, work in a development place, and review diffs before publishing. Roblox Studio Assistant can also create/modify objects and scripts and insert Creator Store assets; generated or inserted assets still need licensing, security and quality review.

References:
- Studio MCP: https://create.roblox.com/docs/studio/mcp
- AI on Roblox: https://create.roblox.com/docs/ai/accelerated-workflows
- Assistant for Studio: https://create.roblox.com/docs/assistant/guide

### Roblox networking and security
Use RemoteEvents for one-way messages, RemoteFunctions only when a synchronous response is genuinely required, and UnreliableRemoteEvents for frequent non-critical state where ordering/reliability can be traded for performance. Validate all client-originated data server-side; clients can fabricate arguments, spam remotes and manipulate local state. Evaluate Roblox server-authority/prediction features for movement-heavy games rather than implementing naïve server-only input response.

References:
- Remote events: https://create.roblox.com/docs/scripting/events/remote
- Security tactics: https://create.roblox.com/docs/scripting/security/security-tactics
- Server authority: https://create.roblox.com/docs/projects/server-authority

### Steam playtest and session architecture
Steam lobbies provide discovery, grouping, metadata and invite flows; they do not themselves provide gameplay packet transport. Select Steam Networking, engine networking or dedicated servers separately based on party size, persistence, latency and cheat-resistance requirements. Steam Playtest uses a separate child app and can gate tester access without mixing test feedback with the main game's review/wishlist flow. Friend Invites are an experimental Playtest feature; enable only if server capacity can handle compounding invitations.

References:
- Steam Playtest: https://partner.steamgames.com/doc/features/playtest
- Steam Matchmaking & Lobbies: https://partner.steamgames.com/doc/features/multiplayer/matchmaking
- Steam Networking: https://partner.steamgames.com/doc/features/multiplayer/networking
- Steam multiplayer overview: https://partner.steamgames.com/doc/features/multiplayer


## 2026-12-31 research update: Studio MCP capabilities and friendslop market signals

### Roblox Studio MCP: capability update
The current Creator Hub documentation describes the built-in local Studio MCP server as more than a script editor. Its documented tool families include script read/search/grep and multi-edit; asset search/insertion; AI generation for animations, meshes, materials, procedural models and avatars; DataModel exploration; playtest controls; and multi-Studio instance targeting via a studio_id. Exact capabilities can change, so query the live docs before building automation against tool names. The server can modify any place the connected Studio session can open; use a development place, Git checkpoint, explicit instance selection and review before publishing.

- Current setup and tool reference: https://create.roblox.com/docs/studio/mcp
- Roblox AI workflow overview: https://create.roblox.com/docs/ai/accelerated-workflows

### Roblox repository workflow
Creator Hub describes Rojo as community-maintained, not a Roblox-maintained dependency. It recommends partially managed Rojo for most Git-using teams: Git is source of truth for code, while places/assets remain on Roblox and can be edited through Team Create/packages. Fully managed Rojo places all assets/models in Git and can support CI-built/published places. Pin Rojo/Wally/Lune via Rokit per project; upgrade intentionally and test.

- https://create.roblox.com/docs/projects/rojo

### Friendslop market: evidence update
Newzoo's December 8, 2026 market article defines friendslop as low-cost, PC-first co-op and tracks a basket of 24 titles because there is no industry-wide definition. Its estimate is about $690M digital revenue across six Western markets from Jan 2024 to Oct 2026; the 2026 Jan-Oct portion is $237M. Its 24-title basket is concentrated: Schedule I, R.E.P.O. and PEAK account for nearly half of tracked revenue. It reports that a typical title earns around 60% of lifetime revenue in its first three months and falls below 10% of peak after roughly four to five months. Treat these as Newzoo's basket and geography, not the whole market.

- https://newzoo.com/articles/games-market-2026-trends

Solarsuit Analytics' Oct 28, 2026 report uses its own Steam market database snapshot. It defines friendslop with tag-based and manually inspected store-page descriptions; it compares Top Wishlisted rank before launch with Top Sellers/reviews and discloses that some samples are small, TikTok virality is not observed directly, and recent launches are still accumulating reviews. Its findings suggest that wishlists alone are not enough: at equal wishlist rank, 7/10 tracked friendslop games started lower in Top Sellers than a typical game. Its sample indicates a highly hit-driven market and short marketing windows for games whose clips suddenly take off. Treat these as secondary market research, not a guaranteed launch formula.

- https://analytics.solarsuit.games/posts/friendslop-virality-to-sales

### Practical decision rules from this research
1. Do not greenlight a clone because the category is growing. Build a differentiating social mechanic and test whether strangers understand it from a short clip.
2. Build a minimal Steam page and capture playtest footage early enough to test the hook before content scope expands.
3. Keep a playable release candidate close if a clip gains traction, but never ship unstable networking or a broken first session to chase a trend.
4. Track wishlist velocity, demo conversion, playtest completion, first-session failure, positive review rate and cohort retention. Separate observable metrics from guesses about virality.
5. Use a prototype kill/continue gate: if external players do not understand the objective quickly, produce memorable cooperative stories, and ask for another round, revise the loop before adding content.



## 2026-12-31 implementation and automation update

### Research collector scope
The repository collector now has three implemented public-source adapters: RSS/Atom feeds, arXiv Atom API queries, and GitHub repository search. It supports feed-specific batch labels and item caps, URL canonicalization, domain blocks, heuristic relevance/evidence triage, SQLite deduplication, and atomic CSV export. GitHub token use is optional and supplied only through the workflow runtime. YouTube and Instagram are explicitly disabled/not implemented; do not imply they are being collected. See docs/ADAPTER_STATUS.md.

The original 39-source catalogue is preserved in data/source_verification_ledger.csv with the source bundle's "verified" label retained as a historical claim, while independent audit status is set to not_independently_audited. A source is promoted only after checking the live URL, exact claim, metric, methodology, version/date and access.

### Reusable Roblox starter and CI
A minimal Rojo-first Luau scaffold is in templates/roblox. Tool versions are pinned in rokit.toml (Rojo 7.7.1, Wally 0.3.2, Lune 0.10.4). A dedicated workflow installs the pinned toolchain, validates the project JSON, builds an .rbxl artifact and uploads it. It does not publish to Roblox. The tool versions reflect the current Creator Hub example and should be upgraded deliberately after testing.

### Engine automation choice
- Roblox: Studio MCP + partially managed Rojo/Git is a practical default for Roblox-specific production.
- Godot: evaluate first for small Steam co-op prototypes when open-source tooling and low-friction headless CI matter. Official docs support headless command-line export; export templates and presets still need configuration.
- Unity: choose when team experience or required packages justify it. GameCI supports GitHub Actions, but requires Unity license activation and secrets.

References:
- https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
- https://game.ci/docs/github/getting-started/
- https://game.ci/docs/github/activation/

### Cost-efficient agent collaboration
Use separate architect, researcher, implementer, test engineer, reviewer and integrator roles. Split by files and contracts, use isolated worktrees, keep long logs in files, use small models for bounded extraction/scaffolding after quality is measured, and reserve stronger models for architecture/security/review. The repository's agent workflow is a process definition; it does not provision or run external agents by itself. See docs/AGENT_WORKFLOW.md.


## Release note: infrastructure 3.2.0 (2026-12-31)

- Collector adapters: RSS/Atom, arXiv API and GitHub repository search.
- Bounded network timeout/retry configuration; optional GitHub token is supplied from the workflow environment.
- SQLite deduplication, atomic CSV export, nightly Markdown digest and optional rolling seven-day digest.
- Dry-run, URL normalization, feed item caps and explicit heuristic-evidence labelling covered by unit tests.
- Roblox template: pinned toolchain, Rojo project map, minimal server/client/shared Luau structure and build-artifact workflow.
- GitHub workflows are configured and active: repository quality, Roblox template build and scheduled research collection. A successful hosted Actions run has not yet been confirmed in this session.
- The 39 inherited sources are listed in data/source_verification_ledger.csv. All remain marked not independently audited until their live claims and methods are checked.



### Steam playtesting and networking architecture
Steam Playtest is a free, low-risk testing feature using an associated child App ID, separate from the main game's app. It can gate tester access and let signups remain on the main store page without mixing playtest activity into the main game's review/wishlist signals. Use it to collect early external-session data before release.

Steam's newer networking APIs include ISteamNetworkingMessages and ISteamNetworkingSockets. Steam Datagram Relay can route peer and dedicated-server traffic over Valve's relay network, protecting player/server IP addresses and in some cases improving routes. Lobbies remain the grouping/invite layer; select and test gameplay transport separately. Steam's docs mark the older ISteamNetworking API deprecated.

Official references:
- https://partner.steamgames.com/doc/features/playtest
- https://partner.steamgames.com/doc/features/multiplayer/networking
- https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking



### Playtest data and automated feedback loop
Instrument a minimal, privacy-conscious event schema (build ID, pseudonymous session ID, platform, party size, round ID, event name and timestamp). Measure time to first objective, objective completion, round duration, disconnect/reconnect, rematch intent and party return. Ask players directly about the first memorable moment; do not infer fun from raw telemetry. Feed consented session summaries into an AI triage step that drafts issues; a human reviews priority and closes bugs only after reproduction. See docs/PLAYTEST_METRICS.md.

### Release gate
Use docs/GAME_RELEASE_CHECKLIST.md to verify Roblox security, persistence, platform QA and rollback; for Steam, verify lobbies, gameplay transport, reconnect/host-loss, Steam Playtest, store assets and release support. CI can build and archive; a human approves production publishing and SteamPipe uploads.


## 2026-12-31 benchmark and reliability update

### Reproducible model/agent evaluation
A versioned benchmark suite now defines three initial engineering tasks:
- Python collector retry bug: deterministic tests for bounded retry behavior and malformed headers.
- Roblox server-authoritative round loop: lobby/countdown/active/results/reset lifecycle, remote validation and player departure handling.
- Steam co-op session reconnect: explicit separation of lobby membership from gameplay transport, reconnect identity, host-loss behavior and failure tests.

The benchmark protocol requires identical task inputs and tool budgets, clean workspaces, pinned model revisions/backends, repeat trials, execution evidence, and human review for subjective criteria. The scorecard weights correctness (40), regression safety (20), maintainability (15), tool efficiency (10), evidence (5), and cost/latency (10). A critical security or data-integrity failure blocks a passing status.

Result records must include model revision, quantization, runtime, tool versions, elapsed time, tokens where available, cost, retries, human repair time, test artifacts and review outcome. Unknown cost must remain unknown, not be recorded as zero.

Repository entry points:
- `benchmarks/README.md`
- `benchmarks/tasks/python-collector-bug.md`
- `benchmarks/tasks/roblox-round-loop.md`
- `benchmarks/tasks/steam-session-reconnect.md`
- `benchmarks/RESULTS_TEMPLATE.md`
- Private Hugging Face evaluation registry: https://huggingface.co/datasets/sadeque-lang/aiopt-evaluations

### Collector retry hardening
The HTTP request helper now validates positive timeout and total-attempt values, uses bounded exponential backoff, caps numeric Retry-After delays at 30 seconds, safely handles malformed Retry-After headers, and treats HTTP 408 as transient. Unit tests cover the retry-delay boundaries and invalid configuration. Hosted CI is the authoritative check; do not claim the change passed until its run concludes successfully.

### Compute access status
Hugging Face authentication and the private evaluation registry are available. A CPU Jobs smoke-test request returned HTTP 402 (billing, payment method or Pro subscription required); no job was created and no compute was consumed. Continue using GitHub-hosted CI or local execution; do not repeatedly submit metered jobs until billing is explicitly available and a task budget is set.



## 2026-12-31 OpenAI execution architecture update

### Correct API and execution model
For new OpenAI-powered automation, use the Responses API rather than treating a text-generation call as a coding agent. The API supports typed function-call items and built-in tools; the application remains responsible for validating and executing client-owned functions and returning each result using its call_id. Keep the model, API, and local execution environment as separate layers.

Official references:
- Responses API migration and capabilities: https://developers.openai.com/api/docs/guides/migrate-to-responses
- Function calling and execution loop: https://developers.openai.com/api/docs/guides/function-calling
- Tool integration patterns: https://developers.openai.com/api/docs/guides/tools
- API quickstart: https://developers.openai.com/api/docs/quickstart

### Required architecture for a repository task runner
1. Read exactly one unchecked queue task and freeze its task ID/text for the run.
2. Give the model a minimal repository map, relevant file excerpts and explicit acceptance criteria; do not send the entire repository by default.
3. Expose narrow function tools such as read_file, propose_patch, apply_patch, run_tests and git_diff. Do not expose unrestricted shell or arbitrary filesystem access.
4. Enforce repository-root path containment, file-size limits, patch size limits, allowed command templates, subprocess timeouts and output truncation in the host application.
5. Require the model to propose a patch; validate it before applying. Keep a clean baseline and isolate each task in a branch or worktree.
6. Run deterministic tests and inspect the final diff. Permit at most one bounded repair cycle unless the task contract explicitly says otherwise.
7. Mark exactly one task complete only after verification. If verification fails, preserve evidence and mark it blocked; never silently skip or repeat it.
8. Record response ID, model ID, API request ID where available, tool calls, elapsed time, token usage, estimated/actual cost, test commands, exit codes and final diff hash. Unknown cost remains unknown.
9. Apply hard limits for wall-clock time, model turns, tool calls, input/output tokens and USD budget. Stop on refusal, incomplete output, tool schema mismatch or limit exhaustion.
10. Keep secrets in environment variables or a secret manager. Never write API keys into prompts, logs, repository files or model-visible tool output.

### Current execution status (truthful)
The committed `tools/overnight_runner.py` is Claude Code CLI-only. It is not an OpenAI runner. The OpenAI SDK package is installed in the current execution environment, but `OPENAI_API_KEY` is not present; therefore no OpenAI API request can be authenticated or run here. No OpenAI spend has occurred. Do not label the OpenAI path operational until a real authenticated run completes a task and its tests.

### Next implementation gate
Build a separate `tools/openai_overnight_runner.py` using Responses API function calling, not by silently changing the existing Claude runner. Add mocked unit tests for tool-call validation, path traversal rejection, task-progress invariants, timeouts and budget stops. Keep the two providers' adapters separate while sharing queue parsing, verification and reporting. A live smoke test requires a user-supplied API key in the local environment; never request or store the key in GitHub.


## 2026-12-31 free compute execution plan

### Default free runner: GitHub Actions
The repository is public, so standard GitHub-hosted Actions runners are the default zero-cost execution environment for this project. Use `ubuntu-latest` (currently documented as 4 vCPU, 16 GB RAM and 14 GB SSD) for Python tests, static analysis, collector runs, artifact builds and bounded benchmark tasks. Public repositories receive free, unlimited use of standard hosted runners; confirm current platform policy before relying on this for a long-running workload.

GitHub-hosted runners are ephemeral: each job receives a fresh VM and the machine is decommissioned after the job. Persist only intentional outputs via Git commits or workflow artifacts. Do not treat Actions as a continuously running VM or store mutable long-lived state on its local disk.

### Workload split
- GitHub Actions: primary zero-cost CPU execution for CI, repository maintenance, collector jobs and reproducible benchmark harnesses.
- Kaggle Notebooks: optional free GPU experiments (quota/session limited); use only for tasks that genuinely need CUDA and save checkpoints/results to durable storage.
- Google Colab: optional interactive notebook runtime for short experiments; resource availability and session lifetime are dynamic and not guaranteed.
- Oracle Cloud Always Free: possible persistent VM option, but account eligibility, home-region capacity and signup/payment verification can be friction points. Never assume provisioning will succeed.

### Security and budget controls
- Do not place OpenAI or Hugging Face tokens in workflow YAML, commits, artifacts or logs. Use repository Actions secrets only after explicit configuration by the owner.
- The OpenAI agent runner remains blocked until a replacement API key is configured as a GitHub Actions secret or in a controlled runtime. Never reuse the key previously exposed in chat.
- Use `permissions: contents: read` by default; grant write access only to a job that needs to commit verified outputs.
- Pin third-party Actions to immutable commit SHAs, cap job duration and concurrency, and upload only non-sensitive artifacts.
- Free compute does not mean free model inference: any external API calls remain separately billable and must have a hard spend cap.
- No persistent background process is assumed. Scheduled workflows are discrete jobs and must checkpoint all durable state.

### Current execution boundary
The repository already has a public-repo quality workflow on `ubuntu-latest`, a scheduled collector workflow and a Roblox build workflow. A push to the default branch triggers the quality workflow. A successful run must be observed before reporting the hosted checks as passing. The GitHub Actions VM can execute deterministic project work now; it cannot make authenticated OpenAI calls until the owner configures a valid secret.


## 2026-12-31 implementation update: first OpenAI runner

A first bounded Responses API runner has been prepared on branch `feat/openai-overnight-runner`.

- Uses the OpenAI Python SDK and Responses API function-call loop.
- Tool allowlist: bounded repository file reads, validated text-only patch application, three fixed checks, and bounded git diff inspection.
- Rejects path traversal, symlinks, binary patches, deletions, renames, credential-like paths, and modifications to CI/dependency policy.
- Requires a clean checkout; does not expose arbitrary shell, network access, package installation, credential reads, deploy, publish, commit, or merge.
- Manual GitHub Actions workflow reads `OPENAI_API_KEY` from repository Actions secrets and uploads proposed patch/status artifacts for review.
- Limits: six turns, 12 tool calls, 1,500 output tokens per response, 30,000 reported total tokens, 30-minute job timeout. Token ceilings are not a USD spend cap.
- Seven focused safety tests are included; live API authentication and tool-calling remain unverified until the workflow is merged and manually dispatched.

Do not describe the runner as operational until the first hosted run succeeds and its artifact and verification results have been reviewed.


## 2026-12-31 roster expansion: Computer Vision

Computer Vision is now a first-class research and engineering track alongside the six AI infrastructure layers. Scope includes classification, detection, segmentation, pose/keypoints, gesture recognition, tracking, OCR, depth, video analytics, vision-language models and edge inference. The detailed baseline stack, evaluation contract, optimization order, OBS gesture-app metrics and privacy guardrails are in [docs/COMPUTER_VISION_WORKFLOW.md](docs/COMPUTER_VISION_WORKFLOW.md).

Operating rule: choose metrics by task, not by a single generic accuracy number. Record dataset provenance/splits, model/checkpoint/license, preprocessing, hardware, end-to-end p50/p95 latency, FPS, memory and per-class failures. The OBS gesture project is a CV benchmark target; its historical 1–5% error goal remains unverified until tested on representative held-out data.

## 2026-12-31 Roblox and Steam evidence recheck

### Roblox
- Official Studio MCP documentation confirms local stdio integration, script read/search/edit, Luau execution and playtest controls. It also warns that a connected client can interact with any place the user can open in Studio; use a development place and least-privilege permission grants. See https://create.roblox.com/docs/studio/mcp and https://create.roblox.com/docs/studio/mcp-open-cloud.
- Current Creator Hub AI workflow docs confirm MCP-assisted data-model interaction, script editing, playtesting and asset workflows: https://create.roblox.com/docs/ai/accelerated-workflows.
- The December 2026 Creator Hub/DevForum updates describe expanded MCP permissions, edit-during-playtest and plugin workflows. Treat exact capabilities as rolling and re-check docs before scripting against tool names: https://devforum.roblox.com/t/studio-updates-better-studio-performance-and-new-mcp-capabilities/5035671.
- Keep the established security baseline: server-authoritative progression/economy, validate client-originated remotes, idempotent persistence, low-end device profiling, and manual production publishing.

### Steam
- Official Steam Playtest docs confirm a separate child App ID, access gating and reduced store/community setup; this remains the recommended controlled external-test path: https://partner.steamgames.com/doc/features/playtest.
- Steam lobbies are for discovery/grouping/invites; select a separate gameplay transport. Steam Networking documents modern messaging/sockets APIs and relay-first routing: https://partner.steamgames.com/doc/features/multiplayer/networking.
- Steam Datagram Relay documentation describes authenticated, encrypted and rate-limited relay traffic that hides endpoint IPs and can improve routes: https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay.
- Remote Play Together is specifically for local/shared-screen multiplayer streamed from the host; only the host needs to own/install the game. It is not a substitute for online game networking: https://partner.steamgames.com/doc/features/remoteplay.

### Market data: qualified, not a forecast
- Newzoo's Dec 2026 report describes a defined 24-title friendslop basket and estimates about $690M digital revenue across six Western markets from Jan 2024 to Oct 2026. It says three titles account for nearly half of that basket's revenue. This is basket-specific third-party market intelligence, not total genre revenue or a forecast: https://newzoo.com/articles/games-market-2026-trends.
- Solarsuit's Oct 28, 2026 analysis reports its own Steam-database cohort and methodology (tagged plus manually classified untagged games), including 444 releases Jan 2025–Sep 2026 and 1,109 in development. It discloses analyst limitations and should remain secondary evidence, not a sales guarantee: https://analytics.solarsuit.games/posts/friendslop-virality-to-sales.
- Product implication: validate a distinctive mechanic with strangers, measure wishlist/demo/playtest conversion and retention, and avoid extrapolating breakout outcomes from hit-heavy samples.

The live recheck was performed on 2026-12-31. It updates source notes, not the original historical dataset or market cohort.


### Roblox platform market metric (secondary, scoped)
Newzoo's Dec 2026 article reports 7.38 billion Roblox PC/console play hours from January–October 2026 (+7.1% year over year) across the 37 markets it tracks, excluding China and India. This is a third-party panel/model estimate with a stated geography and platform scope; it is not Roblox's global first-party analytics and should not be treated as total-platform usage. Source: https://newzoo.com/articles/games-market-2026-trends.
