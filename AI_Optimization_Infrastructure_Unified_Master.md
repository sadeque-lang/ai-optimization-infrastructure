# AI Optimization Infrastructure — Unified Master Context

**Purpose:** compact, evidence-led handoff for the Workflow project.
**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure
**Live portal:** https://ai-optimization-field-guide.vercel.app
**Generated (UTC):** 2027-01-02 12:00:21
**Source revision:** `b7eb628954939e0526e6227f5dbf593a58e92ee5`
**Input SHA-256:** `4e9abb053e7f72f47cd2966a3bd54978f68f45fb6063a94f8c0806a99514692d`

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
# Current repository audit — 2 January 2027

The fresh repository-wide audit and current evidence ledger are maintained in [Full project audit](docs/operations/FULL_PROJECT_AUDIT_2027-01-02.md). This file's original 31 December 2026 assessment is retained below as a historical baseline; do not use its old run IDs or status statements as current.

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

**Historical main snapshot at audit time:** `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`.

## Current verified state

| Area | Current evidence | Boundary / remaining work |

… middle omitted; full source remains versioned …


Run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, ran commit `3887525bd54485c77ff5b449b0c6517d5514b0c6`. Validation and all 18 unit tests passed. Collection completed with 80 discovered candidates and 43 inserted records; the artifact [research-snapshot-52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007/artifacts/18347442127) was uploaded (CSV, SQLite and Markdown digest; 49,231 bytes; SHA-256 `721c5f3cdb2f27606e316a9436d2c043aa9d6b52b8863ad2017e08ce39b4e1e2`). The CSV contains 43 RSS/Atom rows: 36 arXiv, 3 Hugging Face Blog, 3 PyTorch Blog, 1 Simon Willison Weblog. The collector logged a malformed LangChain feed, a vLLM feed 404, and four GitHub search batches returning HTTP 422. The final `git push` failed with non-fast-forward because `main` had advanced after this older run checked out its SHA. This is not evidence of a current-main write-back defect: current `main` workflow is artifact-only with `contents: read`. The scheduled collection and artifact path worked for this attempt, but the full job concluded failure and recurring reliability / review handoff remain unproven.

## OpenAI runner evidence correction

The prior hosted smoke run [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438) authenticated and completed an allowlisted `read_file` call, as recorded in `docs/operations/EXECUTION_LOG_2026-12-31.md`. The correct boundary is: API authentication and a single read-only tool-call smoke are proven; a full coding task through the official workflow, with a reviewed patch and acceptance evidence, remains unproven.

## Current verified status
**Snapshot date:** 2 January 2027  
**Main baseline at audit start:** `77291da7bb6d66f66c07827711c6a91875a136b9`  
**Production website source commit:** `264e79b919013ea619c24051ed3293382d0ad05e`  
**Production portal:** https://ai-optimization-field-guide.vercel.app

- **Repository quality:** main run [53289154482](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53289154482) passed on the 2 January audit baseline. It compiled Python, validated workflow YAML, ran the network-isolated test suite, validated JSON, checked browser JavaScript and validated portal data/internal links.
- **Production:** Vercel deployment `dpl_4TMQctgLepi4sJfFh1sYGfXyZXGY` is READY for website commit `264e79b919013ea619c24051ed3293382d0ad05e`, with the stable alias. Later main changes include documentation, metadata and automation hardening; no website source changed after that deployed commit.
- **Open pull requests:** stale PR #157 (old generated context) and #160 (superseded Nova homepage branch) were closed; their branches were retained. PR #163, #164/#165, #166, #172 and #173 are merged. PR #167 was closed because the bot's manual dispatch check did not satisfy the required PR status; the same generated master and backup were published through #172.
- **Collector/review:** scheduled AI collection [53195616730](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195616730) and automatic review [53195783455](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195783455) passed on 1 January and uploaded artifacts. Latest Roblox/Steam topic snapshot remains 54 unverified leads from the earlier run; a fresh 2 January topic run is not verified.
- **OpenAI runner:** configured model `gpt-6-luna` is listed in current OpenAI API documentation; account access and Actions secret validity remain unknown. Prior hosted smoke is read-only only. A full provider-backed coding task with reviewed patch remains outstanding.
- **Subagents:** Codex project roles and deterministic task/budget contracts exist. Provider-backed child execution and measured token/cost savings are not demonstrated.
- **Computer Vision:** shared research/evaluation only; no downloaded dataset or real benchmark baseline. It's Giving remains in its separate app repository. No 1–5% error rate or other measured performance claim is made.
- **Blood:** experimental early-pre-alpha candidate; no compiler, runtime or dependency adopted.
- **Roblox:** template CI builds an artifact; Studio runtime, multiplayer, DataStore, exploit-resistance and publishing remain unverified. Official Studio MCP docs were refreshed on 2 January.
- **Steam:** workflow/research guidance only; no partner/SteamPipe production integration. Official Playtest, lobby and networking docs were refreshed on 2 January.
- **Governance/operations:** protected main remains in use. Stale PRs were closed without deleting branches. Context compaction is changed to weekly Sunday 21:00 UTC plus relevant documentation pushes/manual dispatch. Weekly Dependabot checks for pip and GitHub Actions were added; major-version proposals #168–#171 were closed pending compatibility review, and PR #173 disabled automatic major updates. Compatible minor update PR #174 upgraded `actions/download-artifact` to v4.3.0; PR #177 removed invalid optional labels.
- **Website QA:** Vercel deployment and deployed files are verified; real-browser route, image-host, mobile, keyboard and accessibility testing remains outstanding. Dashboard metrics are static summaries, not live telemetry.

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

- This improves topic classification and reduces noise but does not validate all 76 leads. Manual source review has now added four candidates from the snapshot to the source register; the rest require triage. No candidate has been installed/adopted.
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


- Studio MCP: https://create.roblox.com/docs/studio/mcp
- AI accelerated workflows: https://create.roblox.com/docs/ai/accelerated-workflows
- Assistant for Studio: https://create.roblox.com/docs/assistant/guide
- Server authority: https://create.roblox.com/docs/projects/server-authority
- Client/server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary

Remote inputs remain untrusted: validate permission, type, bounds, distance, rate and state server-side. Evaluate server authority with client prediction for appropriate movement-heavy games. The repository still has only a template build artifact; no Studio runtime, multiplayer, DataStore, exploit or production-publish test is claimed.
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


… middle omitted; full source remains versioned …

3. **Steam Playtest** uses an associated child App ID and can gate tester access separately from the main game's review/wishlist flow.

Primary references:
- https://partner.steamgames.com/doc/features/playtest
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking
- https://partner.steamgames.com/doc/features/multiplayer/networking

No Steamworks partner integration, App ID, SteamPipe upload or production publishing is configured in this repository. The next meaningful acceptance test is a small playable prototype with lobby/join, transport, disconnect/reconnect, host-loss, packet-loss and external playtest coverage.
### Computer Vision
# Computer Vision Workflow

Status: first-class project track for research, evaluation and deployment standards. Application code is maintained in its own repository; this repository does not own the It's Giving application files. No model training, GPU allocation or production vision service is enabled by this document.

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

## Project ownership boundary


… middle omitted; full source remains versioned …

- HaGRID license and redistribution terms were not revalidated in this pass; it remains a candidate pending direct license confirmation.
- No dataset was downloaded or adopted during this audit. No real-world gesture accuracy, 1–5% error rate, FPS, p95 latency or memory baseline is claimed.

The first benchmark must pin dataset version and license, split identities, model weights, preprocessing, runtime/hardware, and report quality plus end-to-end p50/p95 latency, FPS, memory and failure cases. Keep the It's Giving application source and its Windows/OBS validation in its separate repository.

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
- GitHub Actions checks the source digest weekly (Sunday 21:00 UTC), on relevant main-branch documentation pushes, and on manual dispatch.
- When sources change, the previous full master file is backed up before this compact file is regenerated.
- The original full master is kept permanently as `backups/master-context/original-full-master.md`; five dated compact snapshots are retained by default. Manual dispatch can override only the rolling compact-snapshot count. Git history is the longer-term audit trail.
- The workflow opens a PR; it never pushes to protected main, auto-merges, or deploys production.
- To change project facts, edit the detailed source documents and let compaction regenerate this file. Do not hand-edit generated output.


## 2027-01-02 execution update — remaining-work baseline

**Source of truth:** repository main at `e474c72249b5e24618b2d47b1ab71fdd66d36157`. This addendum supersedes earlier assumptions where noted.

### What worked
- The manual OpenAI runner workflow exists and is enabled. It uses the Responses API, a four-tool allowlist, bounded request/tool/token budgets, bubblewrap-isolated tests, and uploads a review artifact. Its runner code cannot commit, merge, deploy, publish, or run arbitrary shell/network operations.
- Runner unit and mocked integration tests are part of repository CI. These validate safety and control flow without consuming API credits.
- Roblox Studio MCP setup and a private-place read-first procedure are documented; the repo includes a Luau/Rojo starter and CI checks.
- Computer Vision has a metadata evaluator for per-class/macro/micro metrics, p50/p95 latency, throughput and supplied memory measurements. Synthetic fixtures test the evaluator, not model accuracy.
- The site and deployment path exist; the latest production site commit and independent browser acceptance remain separate concerns.

### What did not work / is not yet proven
- **OpenAI:** no complete hosted coding run is recorded in the current Actions evidence. The previous hosted smoke only proved one allowlisted read. The workflow is `workflow_dispatch` only; the available GitHub connection here can inspect runs/files but cannot dispatch a workflow. The user reports the API secret is configured, but secret values and presence cannot be read back. Do not label the hosted coding task complete until a new run and patch artifact are inspected.
- **Roblox:** no disposable Windows Studio place/MCP session is available to this hosted environment. No live DataModel read, edit, playtest or save/publish behavior is proven.
- **Godot:** no Godot executable, project checkout, two-client runtime or network simulator is available in this environment. Do not imply these tests were run.
- **Computer Vision:** no licensed, pinned dataset/model prediction file or target-device measurements are attached. The evaluator is ready for metadata, but accuracy/FPS/memory/latency baselines do not exist.
- **Website:** deployment metadata and repository CI do not prove browser layout, remote image loading, mobile behavior, keyboard navigation or accessibility. No browser session is available here.

### Why / lessons
- Mocked tests cannot prove provider authentication, model availability, correct generated patches or real runtime integration.
- A configured GitHub Actions workflow is not an execution. Trigger, run ID, artifact, logs and final test evidence are all required.
- Windows Studio, Godot clients and target CV hardware require local runtime access. Do not substitute documentation or synthetic fixtures for these tests.
- Do not treat static portal counters as telemetry or hotlinked images as guaranteed assets.

### What not to repeat
1. Do not claim a run happened because a secret or workflow exists.
2. Do not reuse revoked credentials, paste keys into chat, or attempt to inspect secret values.
3. Do not give the coding agent broad write scope, workflow/dependency access, arbitrary shell, network or publishing rights.
4. Do not use a production Roblox place, real user data, public Steam release, or destructive save data for first integration tests.
5. Do not benchmark CV on training data, random adjacent video frames, mixed subjects across splits, or unpinned model/hardware settings.
6. Do not call a deploy READY equivalent to a browser/accessibility pass.

### Next actions and acceptance evidence
1. **OpenAI (first):** GitHub → Actions → OpenAI bounded repository runner → Run workflow on `main`. Task: “Inspect the collector's retry/backoff behavior and improve one concrete reliability edge case in `src/aiopt/` with a focused regression test. Do not modify workflows, dependencies, credentials, generated research artifacts, or unrelated files.” Download the patch/status artifact; check run logs, request/tool/token budgets, scope, and that full tests passed after the final patch. Keep the patch unmerged pending review. Record run ID, artifact digest, usage and test result.
2. **Roblox:** on Windows, create a disposable private place with no production data; enable Studio MCP; start read-only; record Studio/client and MCP versions; inspect the DataModel; make one reversible change; run local server/client playtests; verify save/reopen and undo/version rollback. Do not publish.
3. **Godot:** pin engine version and commit; run headless import/unit tests; launch server plus two independent clients; run a bot scenario; add latency, jitter and packet-loss profiles; capture logs, assertions, FPS and desync/disconnect results. Record exact commands and environment.
4. **Computer Vision:** choose a license-approved dataset and target device; pin checksums, subject/session split, model revision, preprocessing and runtime; generate held-out predictions; run at least three repetitions; report accuracy/F1, FPS, p50/p95 latency, peak memory, false activations and temporal flicker.
5. **Website:** run Chromium desktop and mobile viewport checks on production; verify images, all nav/internal links, console/network errors, keyboard-only navigation, focus visibility, reduced motion, semantic landmarks, contrast and axe/WCAG checks; capture screenshots and attach report. Fix regressions via PR.
6. **Close-out:** update this master, project history and detailed audit with exact evidence only. Merge via protected-main PR after CI; verify Vercel only if website files changed.

**Status:** planning and test harnesses are implemented; the five end-to-end acceptance tasks remain open. The first OpenAI workflow dispatch is blocked only by the missing dispatch capability in this session, not by a confirmed API-key failure.


## OpenAI runner execution evidence — 2027-01-02

Run #53296558271 was manually dispatched on `main` at `e474c72249b5e24618b2d47b1ab71fdd66d36157`. GitHub Actions injected `OPENAI_API_KEY` (masked in logs); package installation and bubblewrap setup succeeded; the OpenAI runner started using configured model `gpt-6-luna`.

**Outcome: failed safely, not an authentication failure.** The runner stopped with `supervisor token budget exceeded` after approximately 17 seconds. The coding task did not complete; no regression test ran and no usable patch was produced. GitHub uploaded artifact `openai-runner-review-53296558271` (334 bytes; SHA-256 `c6bf2c6c88d7b31d45663fd8663b7b921a8e99a10235e663d42efa29a4030f20`). This is effectively an empty/no-change review artifact, not a code proposal.

**What worked:** dispatch, secret injection, runner environment, dependency installation, bubblewrap installation, runner startup and fail-safe artifact upload.

**What failed:** model/agent execution exhausted the supervisor token budget before a bounded edit could be completed. The six-turn, 1,500-output-token-per-turn runner ceiling and 30,000-token UsageLedger do not override the supervisor's separate budget; the observed supervisor stop is earlier. No claim of model completion, tests, or code changes is justified.

**Next correction:** inspect the platform's supervisor budget separately from the repository UsageLedger; reduce task context and task scope, cap initial output lower, require one targeted read before any patch, and add explicit run-level token/turn telemetry. Validate the chosen model ID against the current OpenAI API model catalogue rather than assuming the configured `gpt-6-luna` name is valid. Do not increase limits blindly or retry the same broad task. First run a tiny read-only smoke, then a single-file bounded task, then the coding task. Keep patch review and merge human-controlled.

This evidence supersedes the earlier statement that no hosted dispatch had occurred. The OpenAI end-to-end coding acceptance task remains **not complete**.


## 2027-01-02 parallel execution update

- Production homepage Chromium smoke: HTTP 200 at desktop 1440×1000 and mobile 390×844; no console/page errors, failed requests or broken anchors. Fourteen observed Unsplash backgrounds returned HTTP 200. NASA Earth image delivery was not confirmed in the captured response set.
- axe-core WCAG 2.1 A/AA: zero reported violations at both viewports (20 passed rules and 2 incomplete/manual-review rules per viewport). Keyboard focus begins at the visible “Skip to content” link.
- Found mobile document overflow of 19px at 390px. A narrow-screen CSS containment fix is proposed in this PR; it must be rechecked on the branch/preview before release.
- Repository tests pass: 135/135 with `PYTHONPATH=src python -m unittest discover -s tests -v`. Running unittest without the src path caused 11 import errors; corrected command passes.
- Roblox/Godot/CV real-device integration remains blocked by unavailable local Studio, Godot project/runtime and target CV device/dataset. Existing Roblox starter and CV evaluator are in repository; no Godot project directory was found in the tracked tree scan.
- OpenAI run #53296558271 proved dispatch, secret injection, dependency/sandbox setup and runner startup, then stopped at the supervisor token budget. No coding patch or test run resulted. The configured model ID `gpt-6-luna` is listed in the current OpenAI API catalogue; model-ID invalidity is not the supported explanation. See the execution evidence above and [browser QA record](docs/operations/WEB_QA_2027-01-02.md).


## Corrected runner diagnosis and branch QA — 2027-01-02

- **OpenAI failure root cause correction:** the exact `supervisor token budget exceeded` string is thrown by this repository's `UsageLedger.record()` when cumulative provider-reported tokens exceed its 30,000-token budget. Earlier wording that attributed this to a separate external supervisor budget was incorrect and is superseded. The prior run did not log per-turn usage, so exact totals are unknown. The current configured model `gpt-6-luna` is listed in the official API catalogue; the run is not evidence of model-not-found or authentication failure.
- Runner hardening now limits file/tool output to 5,000 characters, task input to 3,000 characters, response output to 900 tokens, four model turns and eight tool calls; first-request context is compacted and per-turn usage/projected budget telemetry is logged. Local suite passes 136/136. Provider-backed rerun remains pending.
- Site mobile fix is rechecked with the exact PR stylesheet: document/body widths are 1440px at desktop and 390px at 390px mobile. axe-core reports zero WCAG 2.1 A/AA violations at both sizes (20 passes, 2 incomplete/manual review each). Production remains unchanged until merge/deploy.
- Detailed evidence: [WEB_QA_2027-01-02.md](docs/operations/WEB_QA_2027-01-02.md) and [OpenAI runner guide](docs/automation/OPENAI_OVERNIGHT_RUNNER.md).


## Full-site QA closeout — 2027-01-02 (PR branch only)

- Chromium exercised nine site routes at desktop 1440×1000 and mobile 390×844 (18 route/viewport combinations). All returned HTTP 200, document width matched viewport, and no console/page errors or failed requests were recorded.
- axe-core WCAG 2.1 A/AA reported zero violations on every route/viewport. One to three incomplete manual-review items remain per route. Legacy field-guide navigation, query and workflow-card interactions passed; the two prior serious accessibility findings are fixed.
- Fixed legacy app.js selector misuse, filtered navigation observation to in-page anchors, corrected visible-name/contrast issues, and fixed long-path overflow on the knowledge page. Added static regression tests. Repository suite now passes 140/140.
- This is verified against PR-branch assets intercepted into Chromium; production has not yet received these changes. See [WEB_QA_2027-01-02.md](docs/operations/WEB_QA_2027-01-02.md).


## Runner dispatch guard — 2027-01-02

The manual GitHub Actions workflow now defaults to a read-only smoke task (read README, report its heading, run the fixed tests check, no edits). The default remains in the protected workflow; the workflow YAML is syntax-validated in CI. Run this before attempting any coding task after the context-budget hardening.


## Game-development runtime audit — 2027-01-02

- **Godot:** imported and ran the MIT-licensed CodingQuests Godot Multiplayer Starter in a disposable sandbox using official Godot 4.8 stable on Linux. Dedicated server started; two clients registered; a two-bot test harness waited for both clients, both became ready, and the server started a round. One client used the UDP proxy at 80ms one-way delay, ±20ms jitter and 2% loss; bidirectional traffic and dropped datagrams were observed. Network logging used a disposable instrumented copy and test-only bot readiness gate. No candidate source was changed or vendored. Windows 4.7.2 acceptance remains pending. Evidence: [Godot evaluation](docs/game-development/GODOT_MULTIPLAYER_STARTER_EVALUATION.md).
- **Roblox:** the repository's Rojo-first starter and pinned toolchain manifest exist, but Roblox Studio integration has not been run. A local Rokit install stopped at its explicit publisher-trust prompt for StyLua; this was not bypassed. No place build, Studio connection, disposable Windows place, or publish test is claimed. Next step requires toolchain trust approval and a Windows Studio session.
- **Computer Vision:** 141-test repository suite passes, including synthetic evaluator tests. No licensed real-world dataset, pinned model output set or target device benchmark was available; accuracy/FPS/memory/latency baseline remains open.


The Godot smoke is now reproducible in CI via `tools/godot_candidate_smoke.py` and `.github/workflows/godot-multiplayer-smoke.yml`. The script downloads official Godot 4.8, clones the pinned MIT candidate into a temporary directory, instruments only that disposable copy, and asserts the two-client/round/UDP-proxy run. Local run passed all seven assertions. This does not replace Windows Studio/Godot acceptance.


## CI test-scope correction — 2027-01-02

A CI run failed because a unit test attempted to read `.github/workflows/openai-runner.yml` from the network-isolated test copy. The sandbox intentionally excludes protected workflow files, so this was an invalid test assumption, not a runner failure. The test was removed; workflow YAML remains syntax-validated by the repository quality job. Local suite now passes 140/140. Do not weaken sandbox exclusions just to make a unit test read protected workflow files.


## Latest CI / deployment state — 2027-01-02

- Repository quality workflow on PR head `282d0db17d21fb68a8d3e86b8bfbc098ed5356c3` passed (run `53299409441`); the sandbox-safe suite passed 140 tests. An earlier run failed only because a test tried to read a protected workflow file excluded from the test sandbox; that invalid test was removed and documented.
- The Godot smoke script passed locally. Its workflow is new in this PR and is not yet available as a default-branch PR check; it can run after the workflow is merged or by manual dispatch when available.
- A Vercel preview creation attempt failed before build with `git_info_fail` while resolving Git metadata. No preview was produced and production was not changed. Keep PR assets branch-only until merge and deployment can be verified.


## Vercel preview recovery — 2027-01-02

- Git-source deployments through the connected-project API continue to fail at Git metadata resolution (`git_info_fail`). The Vercel project root is configured as `website`.
- Worked around the Git-source failure by deploying the exact 16 tracked files from `website/` via the Vercel file-upload deployment API, preserving the `website/...` paths. Preview deployment **READY**: [ai-optimization-field-guide-as0krz1lx-azman-sadeque.vercel.app](https://ai-optimization-field-guide-as0krz1lx-azman-sadeque.vercel.app), ID `dpl_5hPscuT38B5gjjCt1ybNdaAgwkTD`.
- HTTP requests currently receive 302 to Vercel SSO because project SSO protection applies to preview deployments. Thus deployment build is READY, but authenticated browser content QA remains pending. Production domains and production deployment were not modified.
- The runner's configured API model `gpt-6-luna` was cross-checked against the current official OpenAI API overview; it is listed as GPT-6 Luna. Keep the workflow model unchanged unless API model availability changes. Source: https://platform.openai.com/overview.
- CV candidate discovery: Hugging Face lists `cj-mills/hagrid-sample-30k-384p` as a public 1.01 GB, 31,833-image HaGRID derivative tagged CC BY-SA 4.0. This is a third-party sample, not the canonical dataset. Do not download or use in training until attribution/share-alike obligations, source provenance and project use rights are reviewed. HF metadata: https://huggingface.co/datasets/cj-mills/hagrid-sample-30k-384p.


## Parallel validation update — 2 January 2027

- Latest PR head `8cf0673831e91f7d04da2ccb686e5c5350e97360`: Repository quality CI run [53302339688](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53302339688) passed; Godot multiplayer candidate smoke run [53302339690](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53302339690) passed. Local Python suite: 140/140.
- Roblox pinned toolchain: explicit Rokit trust recorded for the five manifest publishers (Rojo, Wally, Lune, StyLua and Selene). Installed exact pins: Rojo 7.7.1, Wally 0.3.2, Lune 0.10.4, StyLua 2.7.0, Selene 0.33.0. Local checks passed: StyLua clean; Selene 0 errors/0 warnings/0 parse errors; Lune round-state tests passed; Rojo built `RobloxStarter.rbxl` (2.5 KB). This is a Linux template build/test only—not Roblox Studio, Windows or live-place acceptance.
- CV candidate: `travis-moore/egocentric-xr-hand-gestures`, dataset card license CC BY 4.0, 5,396 frames, one person, one session, 16 labels including transition, 21-joint Apple Vision and MediaPipe metadata. Strong fit for a narrow egocentric pinch/hand-tracker comparison; weak fit as a general gesture-recognition benchmark because it is single-subject/single-session. No dataset download or training performed. Source: https://huggingface.co/datasets/travis-moore/egocentric-xr-hand-gestures.
- PR #190 remains open and unmerged. Preview SSO, post-hardening OpenAI provider run, Windows Studio test and target-device CV baseline remain pending.


## Portal rebuild + OpenAI runner smoke — 2 January 2027

- User feedback confirmed the previous preview only redesigned the landing page; secondary pages remained generic and repetitive. Rebuilt the seven secondary routes (architecture, workflows, agents, research, operations, knowledge, history) with route-specific content, current evidence, metrics, next-step panels and source trails. Added responsive menu behavior and shared visual styling. Updated PR #190.
- Static checks: 140 Python tests passed; `node --check website/observatory.js` passed; all seven route templates contain required render targets with no duplicate IDs. A browser automation package was unavailable in the current audit sandbox, so fresh browser/axe verification is explicitly pending.
- New Vercel direct-file preview snapshot is READY: https://ai-optimization-field-guide-nswunpjff-azman-sadeque.vercel.app (deployment `dpl_DpDRnjJ24XdeSbsz456t8fUzQ6x3`). Preview only; production unchanged. User confirmation and authenticated visual QA pending.
- OpenAI runner run [53304761582](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53304761582) succeeded with a deliberately read-only task: README title/first heading returned, fixed tests check exit 0, 5,153 total tokens and two tool calls, no files modified. 334-byte artifact is expected no-change patch/status output. This verifies provider-backed read-only execution, not code-writing task acceptance.
- Roblox workflow is `.github/workflows/roblox-quality.yml`, displayed in Actions as **Roblox template build**. It is present on main and supports manual dispatch. Choose branch `audit/remaining-work-baseline-20270102`; this builds and uploads a place artifact, it does not publish a Roblox experience.

## 2027-01-02 — Consolidated status and repository hygiene

### Verified progress
- OpenAI Actions run #53304761582 passed the bounded read-only provider smoke: README title/heading read, fixed test check exit 0, 5,153 tokens, two tool calls, no file changes. This is not a coding-task acceptance pass.
- Roblox template toolchain passed in disposable Linux: Rojo 7.7.1 build, Wally 0.3.2 installed, Lune 0.10.4 test, StyLua 2.7.0 check and Selene 0.33.0 (zero errors/warnings). Windows Studio, place save/reopen and gameplay acceptance remain open; no publish.
- Godot candidate smoke workflow passed #53302339690, seven Linux assertions. Windows soak/gameplay/internet acceptance remains open.
- Website secondary routes were rebuilt with distinct route content and shared responsive styling. 140 Python tests, JS syntax and static template/ID checks passed. Preview snapshot is READY: https://ai-optimization-field-guide-nswunpjff-azman-sadeque.vercel.app. Authenticated route-by-route browser/accessibility QA is still pending; production was not changed.
- PR #190 is open, mergeable and unmerged. Keep it open until fresh checks, browser QA and review are complete.

### What worked
- Narrow, read-only provider task completed after reducing context/output/tool limits and adding usage telemetry; evidence is clean and bounded.
- Pinned toolchains plus disposable environments produced reproducible Linux smoke evidence.
- Replacing copied generic pages with route-specific content addressed the reported homepage-only redesign issue at source level.
- Protected-main plus PR workflow keeps unreviewed changes out of production.

### What did not / why
- The earlier OpenAI run failed with UsageLedger budget exhaustion: provider-reported token total exceeded the configured 30,000 budget. Exact per-turn amount was not logged. This was not evidence of an API-key or model-ID failure.
- A new authenticated browser QA pass was not possible in the current sandbox; static checks do not prove visual quality, keyboard behavior or accessibility on the new preview.
- Roblox and Godot Linux smokes do not prove Windows Studio/editor acceptance or public deployment.
- CV has synthetic evaluator coverage only; no licensed representative prediction set, real model or target-device baseline exists.
- Steamworks/public release integration and a complete hosted coding-task patch remain unverified.

### Do not repeat
- Do not dispatch broad coding tasks before a tiny smoke and a one-file task; do not raise token limits blindly.
- Do not treat an uploaded artifact, READY deployment, static check or Linux build as proof of end-to-end operation.
- Do not duplicate generic pages or maintain competing master documents as independent sources of truth.
- Do not delete branches merely to reduce the count before checking open PRs, unique commits and recoverability.
- Do not merge PR #190, deploy production, publish Roblox/Steam, weaken SSO/rulesets or rotate credentials without appropriate approval and evidence.

### Next actions
1. Run authenticated browser QA on all nine routes at desktop and mobile: links, menu, console/network, keyboard/focus, reduced motion and axe/WCAG; attach screenshots/report and fix defects on this PR branch.
2. Run one narrow OpenAI single-file coding task with patch artifact and independent tests; keep write permissions scoped to the PR branch and no merge/deploy rights.
3. Run Roblox workflow “Roblox template build” on the audit branch, then Windows Studio disposable-place save/reopen/playtest; no publish.
4. Continue Godot Windows acceptance and CV dataset/license/target-device planning; do not download/train until rights and scope are approved.
5. Reconcile duplicate/stale branches and PRs; keep a 3–5 branch active set after verifying every candidate for open PRs, unique commits and backup tags. Current connector exposes branch search/create/update but no branch-delete operation, so remote deletion requires the repository owner in GitHub UI or an approved Git client. Do not claim branch count reduced yet.
6. Keep this master canonical; append evidence to project history and the detailed audit, then update the portal from the same source through PR/CI.

### Branch policy (target active set: 4)
- main: protected production baseline.
- audit/remaining-work-baseline-20270102: PR #190 integration and QA branch.
- automation/runner-hardening: future bounded runner changes (create only when needed).
- domain/vertical-slices: Roblox/Steam/CV/Godot integration work (create only when needed).

All other branches are cleanup candidates, not presumed safe to delete. Preserve any branch with an open PR or unique unmerged work; archive/backup before deletion. The live branch inventory currently contains 38 branches, so the 3–5 target is not yet achieved.

### Latest PR-head CI confirmation — 2027-01-02
- After the master/history updates, current PR head `b29858d69197495b6349463c9e2dddc1a47e303d` passed Repository quality run [53310650246](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53310650246) and Godot multiplayer candidate smoke run [53310650256](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53310650256). Both completed successfully. PR #190 remains open and unmerged.

## 2027-01-02 — Parallel acceptance and branch reconciliation

### Branch reconciliation evidence
- Inventory: 38 remote branches. Open PR inventory: only PR #190, targeting main. PR #190 has no submitted reviews or inline review threads; it is mergeable and unmerged.
- Merged PR heads in the inventory are safe cleanup candidates only after checking that the branch is not needed by another workflow. Closed-unmerged branch candidates are not safe to delete: `cv/itsgiving-virtual-hand-integration` is 6 commits ahead of main and includes a hand-gesture implementation and tests; `fix/context-compaction-pr-permission-fallback` is 7 commits ahead and changes compaction workflow/tests; `automation/context-compaction-20270101` is 13 commits ahead; `feat/roblox-steam-research-intake-20270101` is 18 commits ahead; `chore/repository-dedupe-blood-integration` is 31 commits ahead; `verify/domain-research-intake-ci` is 32 commits ahead; `feat/domain-research-intake-roblox-steam` is 25 commits ahead; `site/nova-observatory-dashboard-20270102` is 5 commits ahead. These contain potentially unique work and must be preserved or selectively cherry-picked before any deletion.
- `automation/context-compaction-53019608318` is one commit ahead but also needs backup/master-content comparison. No branch deletion is exposed by the connected GitHub action set. Do not delete the unique-work candidates.
- Consolidation rule: merge/cherry-pick reusable work into PR #190 or a small number of domain branches after tests; archive branch refs before deleting. Do not force-push or prune by name pattern alone.

### Browser QA result
- Playwright Chromium was installed in an isolated QA sandbox and attempted all eight portal routes at 1440px and 390px.
- All routes returned HTTP 200 but rendered the Vercel Authentication login page (`title: Login – Vercel`, `h1: Log in to Vercel`) rather than the portal. The run therefore verifies the protection boundary and responsive login page only; it does not verify the actual portal pages. No SSO bypass or protection change was attempted.
- Required next step: authenticated owner browser session or temporary preview access granted through Vercel's normal team controls; then rerun route-by-route screenshots, navigation, console/network, keyboard/focus, reduced-motion and axe checks.

### Acceptance blockers
- OpenAI coding-task run: the connected GitHub toolset has no workflow-dispatch action and the sandbox has no repository OpenAI credential. Do not substitute a local mock or claim provider success. Use the repository's Actions UI with a one-file, test-only task and branch-scoped permissions; then independently inspect patch and CI.
- Roblox Windows Studio and Godot Windows acceptance require a real Windows desktop/editor. Linux smoke cannot substitute. Execute the documented local Studio save/reopen/playtest and Godot Windows client/server checks; no publishing.
- CV benchmark candidate: use a clearly scoped hand-gesture benchmark first, not a broad all-gesture claim. Existing candidate `travis-moore/egocentric-xr-hand-gestures` is CC BY 4.0, 5,396 frames, one subject/session, 16 labels and 21-joint metadata. This is suitable for a small reproducible pilot only; it is not representative of multi-user/general gesture recognition. Freeze train/validation/test splits by session (or report the single-session limitation), establish per-class/macro-F1, confusion matrix, p50/p95 latency and throughput, and record hardware/model/version. No data was downloaded and no training was run in this pass.

### Next parallel lanes
1. Preserve/triage the eight unique-work branches above; compare their file diffs to main and selectively integrate tested, non-duplicate changes into the domain workstream.
2. Obtain normal authenticated Vercel preview access and finish browser QA without weakening SSO.
3. Dispatch one small OpenAI coding task from Actions UI; verify diff, tests and artifacts.
4. Run Windows Studio/Godot acceptance on a Windows machine and capture logs/screenshots.
5. Approve/download a bounded CC BY 4.0 hand-gesture subset and define the target device before claiming a real benchmark.
6. Keep master/history as the single current evidence source; record only completed checks and blockers.