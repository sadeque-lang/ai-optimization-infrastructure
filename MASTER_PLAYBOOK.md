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
