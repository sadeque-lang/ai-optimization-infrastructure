# AI Optimization Infrastructure — Unified Master Context

**Purpose:** compact, evidence-led handoff for the Workflow project.
**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure
**Live portal:** https://ai-optimization-field-guide.vercel.app
**Generated (UTC):** 2026-12-31 18:46:33
**Source revision:** `4d59f06a8e65a198e1bcae54811abdfcb9adf2a2`
**Input SHA-256:** `7c67a6f5111df2161ef22dadb356984441623f8629103de00505a986ca1c59dd`

> This file is a compact navigation and handoff snapshot, not the complete project record. Detailed source documents listed below remain authoritative. The compactor uses deterministic extraction; it does not call an AI model or verify source claims.

## Mission
## Mission

Build a modular, low-friction, evidence-backed AI engineering and automation workspace that improves speed, accuracy, reliability and cost across research, coding, Computer Vision, Roblox, Steam/co-op and platform operations. Prefer deterministic workflows, least privilege, reproducible artifacts and independent verification over broad autonomous loops.

## Architecture
## Six-layer optimization blueprint

### 1. Inference and routing
Profile prompt/output length, concurrency, prefix reuse, TTFT, tokens/sec, p95 latency, GPU memory and cost. Evaluate SGLang, vLLM and llama.cpp against the actual workload. Use batching and quantization only after quality and throughput are measured. Keep hardware-specific results labelled with exact setup.

### 2. Context and retrieval
Ingest versioned documents with provenance. Use hybrid lexical (BM25) and dense retrieval where justified; rerank candidates; preserve citations and source versions. Evaluate retrieval separately from generation using recall, precision, faithfulness and answer correctness. Do not blindly copy generic top-k values or benchmark percentages.

### 3. Orchestration and context hygiene
Use deterministic state graphs, typed task contracts, bounded tool schemas, checkpointing, retries, idempotency and human interrupts. Offload bulky outputs to files, keep concise handoffs, summarize recoverably and isolate noisy sub-tasks. Do not use a model to approve its own high-impact action.

### 4. Coding and delivery pipeline
Use repository instructions (`AGENTS.md` / `CLAUDE.md`), Git branches, small patches, tests-first where practical, independent verification and CI. Keep workflow permissions minimal and dependencies pinned. Produce reviewable artifacts and PRs; do not auto-merge.

### 5. Prompt optimization and model adaptation
Establish a fixed eval set first. Improve prompts and typed program structure before fine-tuning. Consider DSPy/GEPA, Unsloth or Axolotl only when the task, data rights, compute, evaluation and rollback plan justify it. Candidate tool names are not proof of integration.

### 6. Evaluation and observability
Build 20–50 initial outcome-graded cases from real failures, then grow the suite. Use Promptfoo, Ragas, DeepEval, lm-evaluation-harness and Langfuse where they fit. Track correctness, trajectory completion, retrieval quality, latency, cost, regressions and release versions. Vendor benchmarks must remain vendor-attributed.

## Implemented systems and boundaries
## Existing implementation map

| System | Current evidence | Boundary / next proof |
|---|---|---|
| Public research collector | Python collector, RSS/Atom, arXiv and GitHub adapters; tests; scheduled GitHub Actions workflow; successful one-off collection previously recorded | A configured schedule is not proof of a scheduled run. Verify run history and inspect artifact outputs. |
| Research intelligence adapter | Read-only SQLite ingestion, deterministic routing, provenance-preserving candidates and review artifacts; tests in CI | Representative execution against a fresh collector artifact is still required. Candidates remain unverified. |
| Shared automation core | Typed task contract, deterministic topic router, state transitions and JSON checkpoint persistence | Integrate real topic adapters incrementally; retain tool and approval gates. |
| OpenAI runner | Hosted allowlisted read-file smoke test succeeded | Full bounded coding task, patch artifact and independent verification remain outstanding. |
| Claude runner | Local CLI task-queue runner and documentation | Requires an authenticated local CLI and a running host; not a persistent hosted worker. |
| Computer Vision | Research/evaluation plan for detection, segmentation, OCR, tracking, gesture and real-time perception | No measured baseline or production model integration claimed. |
| Roblox | Starter template, CI build path, quality guidance and full Claude/GPT development/release guide | No live Studio, multiplayer, DataStore or public publishing integration claimed. |
| Steam/co-op | Architecture, lobby/networking, playtest and release documentation | No live Steamworks partner, App ID, SteamPipe or public release integration claimed. |
| Website | Static field guide deployed to Vercel through GitHub Actions | READY means deployment succeeded; still perform browser-level accessibility, navigation and link checks. |
| Persistent hosted compute | No persistent VM/job currently claimed; previous Hugging Face Jobs attempt returned HTTP 402 | Do not schedule paid or external compute without approval. |

## Current repository audit
# Repository-wide audit — 31 December 2026

## Executive status

The repository is a governed, staged AI-automation foundation, not a fully autonomous production platform. Main has required CI and an active ruleset. The collector and collector-to-review artifact pipeline are implemented, the OpenAI runner has bounded tool and patch controls, and the public field guide has a production deployment. Important end-to-end behavior remains unverified: the first scheduled collector-to-review handoff, a complete hosted OpenAI coding task, measured Computer Vision baselines, and live Roblox/Steam integrations.

**Current main snapshot after PR #45:** `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`.

## Current verified state

| Area | Current evidence | Boundary / remaining work |
|---|---|---|
| Main governance | Active repository ruleset #30948594 targets the default branch. It requires PRs, successful `python-tests`, resolved review threads, blocks deletion and non-fast-forward updates, and has no bypass actors. | Required approving reviews are set to zero. Continue merging only after required checks pass. |
| Repository quality | PR #39 required check [52904108202](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904108202) and post-merge main quality [52904278729](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278729) passed. Earlier PR #31–#38 checks are recorded in project history. | CI success validates configured checks, not external service behavior or model quality. |
| Source verification ledger | PR #32 repaired the seven-column schema; PR #37 added IDs 50–68 and PR #39 added IDs 72–82. The current ledger has 82 data rows, each with exactly seven columns. | Schema validity and source existence do not independently verify every underlying technical claim. New records preserve source/claim limitations. |
| Research collector | RSS/Atom, arXiv and GitHub repository search are implemented. A real artifact-only run (52877449348) produced a SQLite snapshot with 140 rows. A later scheduled run retry (52835436007, attempt 2) completed collection and uploaded a 43-row CSV/SQLite/digest artifact, but its final commit/push step failed because that older workflow revision attempted to push from an out-of-date checkout. The current `main` workflow is artifact-only and has no commit/push step. | Discovery scores are heuristics, not verification.

[… middle omitted; full source remains versioned …]

## Scheduled collector retry — 31 December 2026

Run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, ran commit `3887525bd54485c77ff5b449b0c6517d5514b0c6`. Validation and all 18 unit tests passed. Collection completed with 80 discovered candidates and 43 inserted records; the artifact [research-snapshot-52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007/artifacts/18347442127) was uploaded (CSV, SQLite and Markdown digest; 49,231 bytes; SHA-256 `721c5f3cdb2f27606e316a9436d2c043aa9d6b52b8863ad2017e08ce39b4e1e2`). The CSV contains 43 RSS/Atom rows: 36 arXiv, 3 Hugging Face Blog, 3 PyTorch Blog, 1 Simon Willison Weblog. The collector logged a malformed LangChain feed, a vLLM feed 404, and four GitHub search batches returning HTTP 422. The final `git push` failed with non-fast-forward because `main` had advanced after this older run checked out its SHA. This is not evidence of a current-main write-back defect: current `main` workflow is artifact-only with `contents: read`. The scheduled collection and artifact path worked for this attempt, but the full job concluded failure and recurring reliability / review handoff remain unproven.

## OpenAI runner evidence correction

The prior hosted smoke run [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438) authenticated and completed an allowlisted `read_file` call, as recorded in `docs/operations/EXECUTION_LOG_2026-12-31.md`. The correct boundary is: API authentication and a single read-only tool-call smoke are proven; a full coding task through the official workflow, with a reviewed patch and acceptance evidence, remains unproven.

## Latest project history
## 16. 31 December 2026 — Expanded subagent source review

Reviewed and integrated the three requested references into [Subagent integration options](../automation/SUBAGENT_INTEGRATION_OPTIONS.md), the Master Bundle, documentation index and public portal:

- Official [ChatGPT Learn subagent guide](https://learn.chatgpt.com/docs/agent-configuration/subagents?surface=app): ChatGPT web delegation is available to eligible accounts; at most intelligence levels it must be requested explicitly. Codex desktop/CLI/IDE supports native delegation and project TOML roles. Child agents inherit parent permissions/provider/MCP settings; each performs additional model/tool work and may increase token use.
- Community [gpt-subagents-api](https://github.com/Wally-Ahmed/gpt-subagents-api): an MCP server/CLI for Claude Code to call a selected OpenAI model through `ask_gpt`, with pattern helpers. It requires Node 18+ and an OpenAI API key; the project describes secret redaction as a best-effort backstop. Recorded as an optional, unadopted candidate pending source/dependency/security review and a sandboxed budgeted pilot.
- Secondary [Codex subagents guide](https://www.codex-docs.com/en/docs/agent-configuration/subagents): incorporated its operational patterns—independent tasks, one editor per file, scoped outputs and parent reconciliation—while preferring official product docs for availability and permission behavior.

**Decision:** native ChatGPT/Codex paths remain the default; the Python scout remains deterministic and model-free; no community MCP bridge, dependency, API key or provider execution was added. Token savings are not assumed. Any pilot must record provider usage, cost, quality and latency against a single-agent baseline. No merge/production claim is implied by this documentation update.


### PR #44 merge and production release — 31 December 2026

PR [#44](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/44) was squash-merged to `main` as `8e8d0b1f315e1ae6b497ded4c1b54ebb3acd3fdd` after repository quality CI and the Vercel Preview both passed for the final PR head `35ad054b8ac8bb10b4bd7ed527007ad3eeef2eda`. All seven inline review threads were resolved; the final review finding on oversized string allocation was fixed with pre-encoding string bounds and a regression test.

- PR quality: [run 53006568971](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53006568971) — success.
- PR preview: [run 53006568964](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53006568964) — success; preview URL [ai-optimization-field-guide-imwwjx5kx-azman-sadeque.vercel.app](https://ai-optimization-field-guide-imwwjx5kx-azman-sadeque.vercel.app).
- Main quality: [run 53006702925](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53006702925) — success.
- Production Vercel workflow: [run 53006702951](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53006702951) — success; deployment READY at [deployment URL](https://ai-optimization-field-guide-bo2en7xoo-azman-sadeque.vercel.app), aliased to [https://ai-optimization-field-guide.vercel.app](https://ai-optimization-field-guide.vercel.app).
- Authen

[… middle omitted; full source remains versioned …]

nistic topic classifier to recognize `topic:coop` and `friendslop` provenance as Steam/co-op. Regression tests cover both forms. The replacement PR #55 is based directly on main after PR #48 merged; its hosted collection/review handoff remains unverified.


### Live query syntax smoke test — 31 December 2026

- Queried all nine configured GitHub search forms through the connected GitHub integration: Roblox, Luau, Rojo, Roblox Studio, Steamworks, multiplayer, co-op, friendslop and Steam multiplayer. All nine were accepted and each returned up to the requested eight repository candidates.
- Additional narrower queries (`topic:roblox language:Luau`, `topic:rojo language:Luau`, `topic:steamworks language:C#`, `topic:steamworks language:C++`) also returned candidates. Broad multiplayer/co-op tags are noisy; the pipeline remains discovery-only and the human review adapter is still required.
- No repositories were cloned or executed. Search acceptance is not a relevance/quality verification and does not prove the scheduled collector or review artifact workflow has run.


### 1 January 2027 — merged quality foundations and current release gate

- PR #49 merged: Roblox Luau formatting, pinned Selene definitions, round-state tests and Rojo build are now on main. This remains a template CI/build foundation, not proof of Studio playtesting, multiplayer, DataStore or public publishing.
- PR #51 merged: the Computer Vision evaluator now rejects non-finite derived throughput. Synthetic fixtures only; no real dataset/model benchmark has run.
- PR #52 merged: the OpenAI runner stops before a seventh Responses API request, and tests execute in a bubblewrap network/PID-isolated copy with sensitive-path exclusion. The first live hosted OpenAI coding task is still pending.
- PR #57 is the mainline rebuild of context compaction after PR #46/#48/#49/#51/#52. It includes the sandbox allowlist for the inert compaction workflow fixture; latest-head CI and Preview are still running.
- PR #55 is the Roblox/Steam intake proposal; a clean rebuild on the latest main is pending because its old PR branch used a stale base commit. No hosted collection/review handoff is claimed.
- PR #54's Blood integration and duplicate-file cleanup are not yet merged or live; the cleanup/Blood work will be rebuilt against the current main after the portal PRs.

## Delivery roadmap
# Topic-Specific AI Automation Systems — Delivery Roadmap

**Status:** implementation roadmap; not a claim that the systems below are already operational.  
**Branch:** `feat/topic-automation-foundation`  
**Baseline:** `main` at `22ec07180f9dd7b4bd8f656a1bab04e76d090be2`

## 1. End goal

Build a portfolio of viable, measurable AI automation systems for the project's actual workstreams:

1. AI/ML research and AI infrastructure optimization.
2. Computer Vision and real-time perception workflows.
3. Roblox game development and QA.
4. Steam/co-op game development, playtesting and release preparation.
5. Shared platform engineering: coding, documentation, data quality, evaluation and operations.

A system is viable only when it repeatedly completes a defined task, produces inspectable evidence and artifacts, passes deterministic checks, stays within explicit time/cost/permission limits, and can recover safely from failure. A chat prompt or a successful API ping is not a viable automation system.

## 2. Target architecture

Use one shared orchestration core with isolated topic workflows. Avoid building four unrelated agent frameworks.

| Layer | Responsibility | Required behavior |
|---|---|---|
| 1. Intake | Scheduled/manual triggers, issues, research feeds, task queue | Validate inputs, assign stable task IDs and reject malformed requests |
| 2. Topic routing | Map task to AI research, CV, Roblox, Steam or platform engineering | Use explicit rules first; model classification is advisory and logged |
| 3. Context retrieval | Fetch relevant repo files, source records, prior task artifacts and approved docs | Preserve source IDs, versions and provenance; never treat discovery score as truth |
| 4. Planning | Convert

[… middle omitted; full source remains versioned …]

y score is heuristic triage, not source verification.
- Current adapters do not provide live YouTube, Instagram, Steam partner or Roblox analytics integrations.
- The local Claude queue runner requires a local authenticated CLI and does not run after the local process ends.
- Secrets, billing, datasets, external account permissions and live publishing need separate controls and explicit approval.

## 8. Immediate next steps

1. Complete branch protection in GitHub repository settings and verify it is active.
2. Merge this roadmap only after repository quality CI passes.
3. Implement Phase 1 task contract, router, state machine and offline tests.
4. Use the existing research collector as the first adapter; verify a scheduled run.
5. Run the OpenAI bounded runner on one harmless benchmark task and inspect its patch and artifacts.
6. Add CV, Roblox and Steam adapters only after the shared runner is reliable.

## 9. Definition of done

A topic automation is ready for controlled recurring use only when it has a written scope, stable inputs, deterministic acceptance tests, source/artifact provenance, bounded permissions and cost, reproducible run logs, tested failure recovery, a rollback path, and a human approval policy for external side effects.

## Domain workstreams
### Research collector and adapter
# Research Collector Adapter Status

Last reviewed: 2026-12-31

| Adapter | Status | Notes |
|---|---|---|
| RSS / Atom | Implemented | Per-feed batch labels and item caps; SQLite deduplication, atomic CSV export and Markdown digests. |
| arXiv API | Implemented | Public Atom API queries from config; failures are logged without stopping other sources. |
| GitHub repository search | Implemented; Batch 1 query corrected in PR | Public repository search API; optional GITHUB_TOKEN improves authenticated rate limits. Historical 422 cause confirmed: old workflow commit `3887525bd54485c77ff5b449b0c6517d5514b0c6` used qualifier-only OR expressions in batches 2–5; replaying all four exact queries returned HTTP 422. Current main already splits those four batches. The exact Batch 1 outcome in the historical run is not verifiable from retained request logs; replay of the configured mixed OR form returns HTTP 422. This PR splits it into three independent queries and tests that no configured query uses qualifier-only OR syntax. |
| YouTube |

[… middle omitted; full source remains versioned …]

### Confirmed historical GitHub 422 root cause

The scheduled run's four warnings were Batch 2 (Inference & Local Serving), Batch 3 (Training, Kernels & RL), Batch 4 (AI Coding & MCP), and Batch 5 (RAG, Evals & LLMOps). The exact config at the run's older commit used OR between topic qualifiers in each batch. Replaying all four exact queries returns HTTP 422 with GitHub's validation message that logical operators apply to text, not qualifiers. Current main already separates those queries. The retained historical logs do not establish Batch 1's actual response. A replay of the configured mixed OR form returns HTTP 422, so this PR splits it into three individual queries. A new collector run remains necessary to validate the full current workflow.
### Roblox
# Roblox workflow audit

## Platform and tooling
- Roblox Studio + Luau are the runtime/editor baseline.
- Rojo is the source sync/build option; choose partially managed mode first unless the asset pipeline is deliberately fully managed.
- Pin Rojo/Rokit/Wally/Lune and formatting/lint/type tooling. Keep the source repository as the recovery point.
- Studio MCP is an interactive development bridge, not a CI substitute. Use development places, trusted clients and reviewed diffs.

## Security and reliability gates
- Server-authoritative economy, inventory, progression, rewards, damage and matchmaking state.
- Validate every client-originated remote: type, range, ownership, cooldown, state transition and distance where applicable.
- Make persistence idempotent and explicitly handle retries/failures.
- Test DataStore, reconnects, character lifecycle, physics, mobile UI, 2+ clients and low-end devices.
- Build `.rbxl` artifacts in CI; production publishing remains manual and protected.

## Recheck scope (2026-12-31)
Official Creator H

[… middle omitted; full source remains versioned …]

Not yet verified
No live Studio session, place, DataStore, remote-event exploit test, live multiplayer session or production experience was audited. This is a documented platform/workflow review, not a game-specific security certification.


## CI foundation added in PR

The Roblox template quality workflow now pins StyLua 2.7.0 and Selene 0.33.0 alongside the existing Rokit toolchain, checks formatting and lint, runs a Lune test for deterministic server-owned round-state transitions, and builds the `.rbxl` artifact. This is a CI foundation only: no live Studio playtest, multiplayer, DataStore, exploit test or production publishing is claimed. Luau type analysis and secret scanning remain follow-up items until separately integrated and verified.
### Steam / co-op
# Steam and multiplayer workflow audit

## Platform architecture
- Steam lobbies provide discovery, grouping and invite flows; choose gameplay packet transport separately.
- Evaluate SteamNetworkingSockets/Messages and Steam Datagram Relay against engine networking or dedicated servers using party size, latency, NAT, reconnect, persistence and cheat-resistance requirements.
- Steam Playtest uses a separate child App ID for gated external testing.
- Remote Play Together is host-streamed local/shared-screen multiplayer; it is not a replacement for online networking.

## Release and test gates
- Test join/invite, host loss, disconnect/reconnect, NAT traversal, packet loss, latency, controller and Steam Deck support as relevant.
- Capture crash-free sessions, reconnect success, session completion, rematch intent and first-session usability.
- Keep App IDs and Steamworks credentials out of source. Build/prepare artifacts in CI; SteamPipe upload and public release require human approval.

## Market data handling
Treat third-party sales/revenue estimates as secondary evidence. Record cohort, geography, date window, classification method and survivorship/hit-concentration bias. Never infer a new game's sales from a hit-heavy basket.

## Recheck scope (2026-12-31)
Official docs reviewed: https://partner.steamgames.com/doc/features/playtest ; https://partner.steamgames.com/doc/features/multiplayer/networking ; https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay ; https://partner.steamgames.com/doc/features/remoteplay .

## Not yet verified
No Steamworks partner account, App ID, live lobby, multiplayer session, Steam Playtest app, SteamPipe release or commercial market dataset was audited. This is a platform workflow review, not release certification.
### Computer Vision
# Computer Vision Workflow

Status: roster addition and research/collector coverage. No model training, GPU allocation or production vision service is enabled by this document.

## Scope

Computer Vision is a first-class track alongside LLM inference, RAG, orchestration, training, coding automation and evaluation.

Workstreams:
- Image classification and visual recognition.
- Object detection and instance/semantic segmentation.
- Pose and keypoint estimation; gesture recognition.
- Multi-object tracking, video analytics and optical flow.
- OCR and document/image understanding.
- Depth estimation, visual localization and vision-language models.
- Edge/mobile inference, camera pipelines and real-time streaming.

## Baseline stack

| Layer | Candidate tools | Selection rule |
|---|---|---|
| Core tensors/training | PyTorch, torchvision | Default research/training foundation; pin versions and record hardware. |
| Image/video I/O | OpenCV | Capture, decode, transform, camera and video pipelines; benchmark end-to-end, not just model t

[… middle omitted; full source remains versioned …]

cting it, confirm support for the target device, runtime and model format; inspect the profiler CLI distribution license separately (the GitHub API returned NOASSERTION for that repository); and compare its measurements with an independently instrumented baseline. For the first Workflow baseline, retain raw frames/labels, dataset split, model/preprocessing versions, accuracy metrics, end-to-end p50/p95, FPS, memory, power and dropped-frame measurements. A vendor demo is not a substitute for measurements on our own hardware.

Related resources: [The IoT Show edge profiling walkthrough](https://www.youtube.com/watch?v=NRIDIJes-4o), [Raspberry Pi + OpenVINO guide](https://www.raspberrypi.com/news/run-ultralytics-yolo-on-raspberry-pi-with-openvino/).

## Non-negotiable operating rules
- Evidence first: distinguish discovery candidates, source-verified claims, tested integrations, and adopted systems.
- Deterministic automation first; use agents only where measured value justifies extra cost and complexity.
- Keep generated research as reviewable artifacts; do not bypass protected-main PR governance.
- Require human approval for merges, production publishing, destructive actions, paid compute, and permission changes.
- Never expose credentials in source, prompts, logs, or artifacts; use least-privilege secret stores.
- Measure task quality, latency, tokens and cost. Do not claim token savings or end-to-end automation without evidence.
- Keep Roblox, Steam and Computer Vision workflows explicitly separated from documentation-only or CI-only progress.

## Source of truth and detailed references
- `docs/architecture/AI_OPTIMIZATION_MASTER_BUNDLE.md`
- `docs/operations/PROJECT_HISTORY_AND_AUDIT.md`
- `docs/architecture/REPOSITORY_AUDIT.md`
- `docs/architecture/TOPIC_AUTOMATION_ROADMAP.md`
- `docs/research/ADAPTER_STATUS.md`
- `docs/game-development/ROBLOX_AUDIT.md`
- `docs/game-development/STEAM_AUDIT.md`
- `docs/computer-vision/COMPUTER_VISION_WORKFLOW.md`
- [Documentation index](docs/README.md)
- [Context compaction and backup runbook](docs/operations/CONTEXT_COMPACTION_AND_BACKUPS.md)
- [GitHub Actions compaction workflow](.github/workflows/context-compaction.yml)
- [Project history](docs/operations/PROJECT_HISTORY_AND_AUDIT.md)
- [Live portal](https://ai-optimization-field-guide.vercel.app)

## Backup and update policy
- GitHub Actions checks the source digest every 15 minutes (best-effort), on relevant main-branch documentation pushes, and on manual dispatch.
- When sources change, the previous full master file is backed up before this compact file is regenerated.
- Five newest dated backups are retained under `backups/master-context/`; Git history is the longer-term audit trail.
- The workflow opens a PR; it never pushes to protected main, auto-merges, or deploys production.
- To change project facts, edit the detailed source documents and let compaction regenerate this file. Do not hand-edit generated output.
