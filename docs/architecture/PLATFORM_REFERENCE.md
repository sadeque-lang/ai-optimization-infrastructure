# AI Optimization Infrastructure — Platform Reference

**Repository:** [sadeque-lang/ai-optimization-infrastructure](https://github.com/sadeque-lang/ai-optimization-infrastructure)  
**Version recorded in package metadata:** 3.2.0  
**Last reconciled:** 2026-12-31  
**Status:** Documentation describes implemented code and separately labels planned or unverified integrations.

## 1. Purpose and boundaries

This repository is a modular workspace for evidence-aware AI optimization research, bounded AI-assisted coding, Computer Vision experimentation, and game-development workflows. It is not a single always-on autonomous service. GitHub Actions jobs are ephemeral; scheduled jobs start, execute, upload artifacts, and terminate.

The repository uses a review-first model:
- deterministic scripts and CI checks before autonomous agent loops;
- read-only GitHub permissions for collection and model-runner workflows;
- artifacts for generated research and proposed code changes;
- human review before merge, publishing, account changes, or paid compute;
- explicit separation between source discovery, source verification, and benchmark reproduction.

## 2. Architecture at a glance

| Domain | Primary implementation | Inputs | Outputs | Execution state |
|---|---|---|---|---|
| Research collection | `src/aiopt/collector.py`, `config.json` | Public RSS/Atom, arXiv, GitHub search | CSV, SQLite, Markdown digests, Actions artifact | Implemented; hosted one-off collection passed |
| Source verification | `data/source_verification_ledger.csv`, research docs | Candidate sources and exact claims | Claim-level status and review notes | First-pass ledger exists; further verification required |
| Bounded OpenAI runner | `tools/openai_overnight_runner.py` | One manual task, `OPENAI_API_KEY` secret | Proposed patch/status artifact | API/tool smoke passed; full coding task pending |
| Claude queue runner | `tools/overnight_runner.py` | Local queue and authenticated Claude CLI | Local changes/logs/reports | Local-machine workflow; not a hosted persistent worker |
| Computer Vision | CV workflow charter and research batch 6 | Datasets, models, camera/video workloads | Evaluation records and benchmark reports | Research coverage; no baseline benchmark claimed |
| Roblox | Luau/Rojo template and quality workflow | Template source and pinned toolchain | Built `.rbxl` artifact | Template CI exists; no live game integration claimed |
| Steam/co-op | Architecture, playtest and release guidance | Prototype, Steamworks configuration, playtest data | Design decisions and release evidence | Documentation only; no live Steamworks integration |
| Repository quality | `.github/workflows/quality.yml` | Python source, tests, JSON config | CI result | Implemented |

## 3. AI optimization blueprint

The source bundle defines six layers. Treat the listed products as candidates and the numeric claims as source-specific results, not universal guarantees.

### Layer 1 — inference routing
- Shared-prefix and multi-turn workloads: evaluate SGLang/RadixAttention.
- Stateless/high-volume serving: evaluate vLLM batching, chunked prefill and prefix caching.
- Local/edge structured extraction: evaluate llama.cpp with suitable GGUF quantization and grammar constraints.
- Compare on the target model, hardware, prompt distribution and concurrency. Record TTFT, inter-token latency, throughput, p50/p95, memory and cost.

### Layer 2 — contextual retrieval
- Ingest documents with stable IDs, source metadata and version information.
- Evaluate contextualized chunks, dense retrieval and BM25/hybrid retrieval.
- Retrieve a wider candidate set, rerank, and measure recall/precision and failure categories.
- The 67% retrieval-failure reduction in the source bundle is an Anthropic benchmark result under its reported conditions, not a deployment promise.

### Layer 3 — orchestration and context hygiene
- Prefer deterministic routing, chaining, parallelization and bounded subflows.
- Use state/checkpointing when a workflow needs recovery or human approval.
- Store bulky tool outputs externally and pass concise references/previews.
- Apply context compaction only when recoverable source state is retained.
- Keep tool order and schemas stable where prompt caching matters.

### Layer 4 — coding pipeline
- Maintain concise repository instructions (`AGENTS.md`).
- Use Explore → Plan → failing test → implementation → independent verification.
- Isolate workstreams with branches or worktrees.
- Run deterministic lint, compile, tests and build checks outside model judgment.
- Require review of every proposed diff; no agent auto-merges or publishes.

### Layer 5 — prompt optimization and training
- Try metric-driven prompt/program optimization before fine-tuning.
- Fine-tune only when a stable task distribution and evaluation set justify it.
- Candidate tools in the research bundle include DSPy/GEPA, Unsloth, Axolotl, Liger Kernel and FlashAttention.
- Capture exact model, data, hardware, runtime and license details.

### Layer 6 — evaluation and observability
- Build an outcome-graded suite from actual failures.
- Separate retrieval, generation, tool-use and trajectory quality.
- Keep regression gates in CI and trace production-like runs where permitted.
- Candidate tools include Promptfoo, Ragas, DeepEval, lm-evaluation-harness and Langfuse.
- Do not treat a heuristic discovery score as a quality score or source-verification result.

## 4. Workflow catalog

### 4.1 Public research collector
**Files:** `src/aiopt/collector.py`, `run_collector.py`, `config.json`, `.github/workflows/nightly-collector.yml`.

Implemented adapters:
- RSS/Atom blog feeds;
- public arXiv Atom API;
- GitHub repository search.

Explicitly disabled/not implemented:
- YouTube adapter;
- Instagram adapter;
- Steam sales/Steamworks partner adapter;
- Roblox analytics/Studio live adapter.

The scheduled workflow is configured for `20:00 UTC` daily (02:00 Asia/Dhaka). It runs compile/tests/config validation, installs the package, collects, and uploads a snapshot artifact. Its token permission is `contents: read`; generated data is not pushed to the repository. A successful one-off run is evidence of that run only, not proof that the recurring schedule has fired.

### 4.2 OpenAI bounded repository runner
**Files:** `tools/openai_overnight_runner.py`, `.github/workflows/openai-runner.yml`, `docs/OPENAI_OVERNIGHT_RUNNER.md`.

- Manual `workflow_dispatch` only.
- Reads `OPENAI_API_KEY` from GitHub Actions secrets.
- Model configured in the workflow: `gpt-6-luna`.
- Read-only repository token.
- Exposes bounded file read, validated patch application, fixed checks and diff inspection; no arbitrary shell/network/credential reads or deployment.
- Produces a patch and status artifact for review; no auto-commit or auto-merge.
- Current evidence: one-off hosted API authentication and allowlisted `read_file` tool-call smoke succeeded; it produced no code patch. The official manual workflow has not been shown to complete a full coding task. Do not call the full autonomous coding workflow operational until a bounded task, tests and artifact review succeed.

### 4.3 Claude CLI task queue
**File:** `tools/overnight_runner.py`.

This is a local-machine runner, not a hosted persistent VM. It requires a machine with Claude Code CLI installed and authenticated, a task queue, and a user-controlled process lifetime. The documented limits and budget cap are in [Overnight runner](../automation/OVERNIGHT_RUNNER.md). It must not be described as running after the current ChatGPT session ends.

### 4.4 Computer Vision research and benchmarking
**File:** [Computer Vision workflow](../computer-vision/COMPUTER_VISION_WORKFLOW.md).

Coverage includes classification, detection, segmentation, pose/gesture, tracking, OCR, depth, VLMs and real-time camera pipelines. Candidate stack includes PyTorch, torchvision, OpenCV, timm, Transformers, RF-DETR, MediaPipe, supervision and FiftyOne. Inclusion in the roster does not mean dependencies are installed or model benchmarks have been run.

Every CV experiment must record dataset/version/license/splits, exact checkpoint, code and package versions, preprocessing, hardware, quality metrics, latency/FPS, memory and robustness. For the OBS gesture workload, measure per-class precision/recall, false activations, misses, p50/p95 latency, FPS, resource use and dropped frames.

### 4.5 Roblox development
**Files:** `templates/roblox/`, `.github/workflows/roblox-quality.yml`, `docs/GAME_DEVELOPMENT_WORKFLOWS.md`, `docs/ROBLOX_AUDIT.md`.

The current template uses Luau and a pinned Rojo/Rokit toolchain. CI validates project JSON, builds a place file and uploads it as an artifact. The workflow does not publish to Roblox. Roblox Studio MCP is a separately permissioned local integration; review the current Creator Hub permissions and select the intended Studio instance before use.

Production rules: server-authoritative economy/progression/damage, validate every remote, rate-limit requests, make persistence idempotent, and test DataStore, lifecycle, replication and multiplayer behavior separately. Template CI is not proof that a specific live game is secure or functional.

### 4.6 Steam/co-op development
**Files:** `docs/GAME_DEVELOPMENT_WORKFLOWS.md`, `docs/GAME_RELEASE_CHECKLIST.md`, `docs/PLAYTEST_METRICS.md`, `docs/STEAM_AUDIT.md`.

The documented approach is to prototype a short, distinctive social loop, compare engines with a small networking spike, and use Steam Playtest for controlled external testing. Steam lobbies provide discovery/grouping/invites; gameplay transport is a separate design decision. Remote Play Together is host-streamed local multiplayer, not a substitute for online multiplayer transport.

No Steam App ID, partner integration, live lobby, Playtest configuration or SteamPipe build is currently claimed as configured. Publishing and uploads remain manual/approved.

### 4.7 Repository quality
**File:** `.github/workflows/quality.yml`.

Runs on push, pull request and manual dispatch. It compiles Python, runs unittest discovery and validates `config.json`. It has read-only permissions, a 15-minute job timeout and does not cancel in-progress checks.

## 5. Data and artifact map

| Path | Purpose | Persistence / handling |
|---|---|---|
| `config.json` | Collector feed, query, filter and network settings | Version-controlled configuration |
| `data/research.csv` | Collected source candidates | Generated runtime output; artifact |
| `data/research.sqlite3` | URL deduplication and collector state | Generated runtime output; artifact |
| `reports/nightly_digest.md` | New discoveries from a run | Generated runtime output; artifact |
| `reports/weekly_digest.md` | Rolling seven-day rollup when requested/triggered | Generated runtime output; artifact |
| `data/source_verification_ledger.csv` | Source/claim review states | Version-controlled governance data |
| `benchmarks/` | Task contracts and benchmark result templates | Version-controlled test definitions |
| `build/RobloxStarter.rbxl` | Built Roblox template | CI artifact, not a production publish |

See [Data catalog](../research/DATA_CATALOG.md) for field definitions and handling.

## 6. Branch and review model

See [Branch strategy](BRANCH_STRATEGY.md). Workstreams have separate branch names for collector, OpenAI runner, Roblox CI, quality CI, research catalog, source verification, Computer Vision, Roblox, Steam and master documentation.

Important: branch separation is a collaboration convention. The default branch has not been reported as protected. Required checks, force-push restrictions and merge queue settings must be configured and verified in GitHub settings before relying on branch protection.

## 7. Security and approval boundaries

Never commit API keys, access tokens, cookies, Steamworks credentials, signing keys, private camera footage or private datasets. Use GitHub Actions secrets for hosted credentials. Do not paste credentials into prompts, issue bodies, logs or artifacts.

Explicit approval is required before:
- paid compute, GPU rentals or cloud Jobs;
- production publishing, SteamPipe uploads or release changes;
- account permission changes;
- destructive operations or deletion;
- branch protection/ruleset changes;
- automatic merging or other repository governance changes.

No paid Hugging Face VM/job or persistent VM is assumed. A prior Hugging Face Jobs attempt returned HTTP 402 and did not create a job. GitHub-hosted Actions runners are ephemeral and should not be described as persistent VMs.

## 8. Source and claim policy

The supplied master bundle labels 39 sources “verified.” The repository ledger records first-pass row-level statuses and caveats; it does not make every claim verified. There are 49 ledger records in the audit snapshot: 39 inherited records plus 10 additional Roblox, Steam, market and CV references. Some entries are primary sources, some secondary, some partially supported, and some pending.

Before promoting a claim:
1. Open the exact source and record the access/retrieval date.
2. Separate source existence from the exact claim being made.
3. Capture the relevant excerpt/table and methodology.
4. Mark vendor-reported, secondary or independently reproduced status.
5. Preserve scope, hardware, dataset and workload limitations.
6. Never generalize a best-case benchmark into a universal guarantee.

## 9. Related documentation

- [Repository audit](REPOSITORY_AUDIT.md)
- [Master playbook](MASTER_PLAYBOOK.md)
- [Agent workflow](../automation/AGENT_WORKFLOW.md)
- [Adapter status](../research/ADAPTER_STATUS.md)
- [Research register](../research/RESEARCH_REGISTER.md)
- [Hugging Face integration](../automation/HUGGING_FACE_INTEGRATION.md)
- [OpenAI runner](../automation/OPENAI_OVERNIGHT_RUNNER.md)
- [Claude runner](../automation/OVERNIGHT_RUNNER.md)
- [Computer Vision](../computer-vision/COMPUTER_VISION_WORKFLOW.md)
- [Game development](../game-development/GAME_DEVELOPMENT_WORKFLOWS.md)
- [Playtest metrics](../game-development/PLAYTEST_METRICS.md)
- [Game release checklist](../game-development/GAME_RELEASE_CHECKLIST.md)
- [Branch strategy](BRANCH_STRATEGY.md)
- [Source verification ledger](../../data/research/source_verification_ledger.csv)
