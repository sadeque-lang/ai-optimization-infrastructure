# AI Optimization Infrastructure — Unified Master Context

**Purpose:** compact, evidence-led handoff for the Workflow project.
**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure
**Live portal:** https://ai-optimization-field-guide.vercel.app
**Generated (UTC):** 2026-12-31 20:07:26
**Source revision:** `06c85f9cb81cc1d8b90f7504cdb73973d8cd9d8b`
**Input SHA-256:** `b6745f1f9beff769f88f0b8307d45a9d5a677ea38322e0bc4323ba592dd1a57c`

> This file is a compact navigation and handoff snapshot, not the complete project record. Detailed source documents listed below remain authoritative. The compactor uses deterministic extraction; it does not call an AI model or verify source claims.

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

**Historical main snapshot at audit time:** `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`.

## Current verified state

| Area | Current evidence | Boundary / remaining work |
|---|---|---|
| Main governance | Active repository ruleset #30948594 targets the default branch. It requires PRs, successful `python-tests`, resolved review threads, blocks deletion and non-fast-forward updates, and has no bypass actors. | Required approving reviews are set to zero. Continue merging only after required checks pass. |
| Repository quality | PR #39 required check [52904108202](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904108202) and post-merge main quality [52904278729](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52904278729) passed. Earlier PR #31–#38 checks are recorded in project history. | CI success validates configured checks, not external service behavior or model quality. |
| Source verification ledger | PR #32 repaired the seven-column schema; PR #37 added IDs 50–68 and PR #39 added IDs 72–82. The current ledger has 82 data rows, each with exactly seven columns. | Schema validity and source existence do not independently verify every underlying technical claim. New records preserve source/claim limitations. |

… middle omitted; full source remains versioned …


Run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, ran commit `3887525bd54485c77ff5b449b0c6517d5514b0c6`. Validation and all 18 unit tests passed. Collection completed with 80 discovered candidates and 43 inserted records; the artifact [research-snapshot-52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007/artifacts/18347442127) was uploaded (CSV, SQLite and Markdown digest; 49,231 bytes; SHA-256 `721c5f3cdb2f27606e316a9436d2c043aa9d6b52b8863ad2017e08ce39b4e1e2`). The CSV contains 43 RSS/Atom rows: 36 arXiv, 3 Hugging Face Blog, 3 PyTorch Blog, 1 Simon Willison Weblog. The collector logged a malformed LangChain feed, a vLLM feed 404, and four GitHub search batches returning HTTP 422. The final `git push` failed with non-fast-forward because `main` had advanced after this older run checked out its SHA. This is not evidence of a current-main write-back defect: current `main` workflow is artifact-only with `contents: read`. The scheduled collection and artifact path worked for this attempt, but the full job concluded failure and recurring reliability / review handoff remain unproven.

## OpenAI runner evidence correction

The prior hosted smoke run [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438) authenticated and completed an allowlisted `read_file` call, as recorded in `docs/operations/EXECUTION_LOG_2026-12-31.md`. The correct boundary is: API authentication and a single read-only tool-call smoke are proven; a full coding task through the official workflow, with a reviewed patch and acceptance evidence, remains unproven.

## Latest project history
- [PR #53](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/53) supersedes the earlier PR #50 branch and is stacked on PR #48. It adds separate weekly Roblox/Luau and Steam/co-op public GitHub discovery. It bypasses the AI-only relevance gate only in its isolated config, preserves the originating GitHub query in source snippets for deterministic topic routing, and feeds the existing read-only review artifact pipeline. Initial CI caught an import-path defect; the module was moved into `src/aiopt/topic_research.py` with a thin CLI wrapper. The replacement PR #55 received a fresh successful repository-quality run [53013497727](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53013497727). No hosted collector/review handoff is yet verified. PR #50 was closed as superseded, not merged.
- Merged [PR #51](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/51) for a dependency-free Computer Vision classification evaluator, real-time gesture-recognition benchmark contract, dataset candidate review and three proposed source-ledger entries. Latest repository quality run [53018196999](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53018196999) passed after the derived-throughput overflow guard. Synthetic fixtures validate evaluator behavior only; no dataset has been downloaded and no real model benchmark has been run.
- Merged [PR #52](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/52) for mocked OpenAI Responses API integration tests. The tests exercise bounded read/patch/test/review flow and prove a patch after tests invalidates the test pass. Repository quality run [53016770413](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53016770413) passed with the test suite executed in a network-isolated bubblewrap sandbox, including sensitive-file exclusion and the exact six-request ceiling. This is mocked integration evidence, not a live API coding task.
- PR #46, #48, #49, #51 and #52 have merged. PR #57 is the current compaction proposal; PR #55 is being rebuilt on the latest main after the base advanced. PR #54 remains under review and unmerged. PR #47, #50 and #53 were closed as superseded. The portal has not yet been updated by these documentation/workflow changes. Human approval remains required for all merges/releases.
- The connected GitHub controls available during this work did not expose a manual workflow-dispatch action. The first real hosted OpenAI coding task and first hosted topic-research collection/review handoff remain outstanding.


### Computer Vision dataset review — 31 December 2026

- Added public dataset candidates to the CV evaluation guide: HaGRID/HaGRIDv2 for static gestures, Qualcomm Jester for dynamic video gestures, and an EgoHands derivative for hand localization only.
- HaGRIDv2's official repository reports 1,086,158 FullHD images, 33 gesture classes, 1.5 TB, and a 76/9/15 split by subject `user_id`; a 512px variant is listed at 119.4 GB. The repository describes its license as a variant of CC BY-SA 4.0 and links a specific license PDF. Exact terms remain to be reviewed before download or commercial use.

… middle omitted; full source remains versioned …

- Branch cleanup run [53027876264](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027876264) deleted the merged PR #73 branch. Across the three cleanup runs, 60 proven-merged refs have been deleted; 18 other refs remain preserved for review because they are not proven merged.
- Context compaction run [53027876325](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027876325) generated PR #74 from source revision d2d16b700ed9979a70fcc8101fd1787e603a37e3. Audit found the previous rotation would have deleted the original full master. PR #74 now adds permanent original-full-master.md, generator version 3, fail-closed migration logic and tests that keep five rolling compact snapshots separately. A follow-up compaction after merge will refresh the root snapshot with the new generator and current history.


### 1 January 2027 — initial Roblox and Steam candidate verification

- Checked GitHub metadata, default-branch README, available license files and latest-release metadata for ten repositories. The detailed source-level report is [ROBLOX_STEAM_VERIFIED_CANDIDATES_2027-01-01.md](docs/research/ROBLOX_STEAM_VERIFIED_CANDIDATES_2027-01-01.md); ledger rows 84–93 record the checks.
- Priority evaluation leads: RoDev Architect (MIT Codex skill), Friendslop Template (MIT/Godot ENet), How to Zombie (MIT/GodotSteam) and steamship (MIT OR Apache-2.0/SteamCMD deployment). Renium is relevant but AGPL-3.0 requires a licensing gate.
- StudioForge and ZeroDev are proprietary external products; Alien: Isolation Co-op is early alpha with no license detected and telemetry considerations. MERIDIAN and Roblox Project Foundation also have no license detected.
- This is metadata/README-level verification only. No repository was cloned, installed, built, executed, benchmarked or adopted; publisher claims and security statements remain unverified.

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

… middle omitted; full source remains versioned …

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

Last reviewed: 2027-01-01

| Adapter | Status | Notes |
|---|---|---|
| RSS / Atom | Implemented | Per-feed batch labels and item caps; SQLite deduplication, atomic CSV export and Markdown digests. |
| arXiv API | Implemented | Public Atom API queries from config; failures are logged without stopping other sources. |

… middle omitted; full source remains versioned …


Ten discovery candidates received a metadata/README/license/release check. The [shortlist report](docs/research/ROBLOX_STEAM_VERIFIED_CANDIDATES_2027-01-01.md) records the evidence and adoption gates. Priority evaluation leads are RoDev Architect (MIT Codex skill), Friendslop Template (MIT/Godot ENet), How to Zombie (MIT/GodotSteam) and steamship (MIT OR Apache-2.0/SteamCMD deployment). Renium is technically relevant but AGPL-3.0 requires a licensing gate. StudioForge and ZeroDev are proprietary products; Alien: Isolation Co-op has no detected license and is early alpha. MERIDIAN and Roblox Project Foundation also have no license detected. No candidate was installed, cloned, executed, benchmarked or adopted.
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


… middle omitted; full source remains versioned …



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

… middle omitted; full source remains versioned …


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
- The original full master is kept permanently as `backups/master-context/original-full-master.md`; five dated compact snapshots are retained by default. Manual dispatch can override only the rolling compact-snapshot count. Git history is the longer-term audit trail.
- The workflow opens a PR; it never pushes to protected main, auto-merges, or deploys production.
- To change project facts, edit the detailed source documents and let compaction regenerate this file. Do not hand-edit generated output.
