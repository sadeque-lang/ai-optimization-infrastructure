# AI Optimization Master Bundle — Repository Edition

**Canonical operating guide** for Claude, GPT/Codex, human contributors and scheduled workflows. Snapshot: 31 December 2026.

## Mission

Build a modular, low-friction, evidence-backed AI engineering and automation workspace that improves speed, accuracy, reliability and cost across research, coding, Computer Vision, Roblox, Steam/co-op and platform operations. Prefer deterministic workflows, least privilege, reproducible artifacts and independent verification over broad autonomous loops.

## Operating contract for Claude and GPT

1. **Evidence first.** Preserve source URL, publisher, retrieval date, exact claim and limitations. Separate primary sources, vendor-reported results, secondary benchmarks, community tutorials and unverified leads.
2. **Measure the workload.** Compare task quality, latency (TTFT/p50/p95), throughput, memory/VRAM, failure rate and cost under the same model, hardware, prompts, data and concurrency.
3. **Workflow before agent loop.** Prefer routing, chaining, parallelization and evaluator gates. Use autonomous loops only when the task genuinely needs them and budgets are explicit.
4. **Least privilege.** Allowlist tools, paths, APIs and write scopes. No arbitrary shell, secret disclosure, broad repository write access or live account actions by default.
5. **Plan, then patch.** Inspect current code and docs, propose a small plan, add or update tests, implement one vertical slice, run deterministic checks, review the diff and report exact outcomes.
6. **Human approval.** Require explicit approval for production publishing, merge, destructive changes, live DataStore changes, paid compute, permission changes and external account operations.
7. **No invented evidence.** Report failures, skipped steps, missing tests and unknowns. Never infer a successful schedule from a configured cron or a production UX test from a Vercel READY state.

### Working commands

- `/architect [use-case]` — map a use case to the six layers, with a measured baseline and candidate stack.
- `/audit [workflow/repo/prompt]` — identify bottlenecks, trust boundaries, missing tests and prioritized fixes.
- `/deploy-collector` — inspect/configure the existing collector workflow; keep scheduled collection read-only and artifact-based.
- `/build-eval [task]` — create an outcome-graded evaluation suite from real failure cases.
- `/expand [topic]` — add non-duplicate sources with claim-level evidence, provenance and caveats.

These are task conventions, not permission to bypass repository governance or external-service controls.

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

## Collector: authoritative implementation and runbook

The repository implementation is authoritative:
- Code: `src/aiopt/collector.py`
- Entrypoint: `run_collector.py`
- Config: `config.json`
- Workflow: `.github/workflows/nightly-collector.yml`
- Tests: `tests/test_collector.py`
- Status: `docs/research/ADAPTER_STATUS.md`

Current adapter status:
- RSS/Atom: implemented.
- arXiv Atom API: implemented.
- GitHub public repository search: implemented; optional `GITHUB_TOKEN` improves rate limits.
- YouTube: disabled / not implemented in the current collector.
- Instagram: no automated collector. Use the documented manual video-intake workflow for public URLs or user-provided media; no scraping, login automation or cookie use. Current Aiden Johnston source review is metadata-only and the actual video has not been accessed.
- Google News RSS: not implemented.

The current scheduled workflow is configured for `0 20 * * *` UTC (02:00 Bangladesh time, UTC+6). It validates/tests, installs the package, collects public sources and uploads CSV, SQLite and report artifacts. It uses read-only repository permissions and does not push generated research data to main. Verify a real `schedule` event before claiming recurring success.

### Why the supplied v2 script is not copied as the production collector

The original bundle's v2 script is a useful design reference but is not a safe drop-in replacement:
- It attempts to commit and push collector outputs directly to the default branch, which conflicts with this repository's PR-required ruleset.
- It writes deduplication state before the CSV append is known to have succeeded; a later output failure can suppress a candidate on the next run.
- YouTube channel-ID resolution scrapes channel HTML and is brittle; it is not an official stable API contract.
- Instagram RSSHub mirrors and Google News indexed links are best-effort third-party paths, not dependable official source adapters.
- Its evidence score is lexical triage, not fact-checking or source verification.

Use the current tested collector and artifact workflow. Port additional features only behind tests, rate limits, provenance, failure-safe state handling and explicit adapter status.

## Research source catalogue and claim hygiene

The original bundle's 39 source rows have been migrated into the repository's claim-level ledger, then expanded with Roblox, Steam and Computer Vision sources:
- [Source verification ledger](../../data/research/source_verification_ledger.csv) — 83 entries at this snapshot.
- [Trusted source registry](../../data/research/trusted_source_registry.csv) — publisher trust class and scope.
- [Research register](RESEARCH_REGISTER.md) — topic-oriented index.
- [Source audit](SOURCE_AUDIT_2026-12-31.md) — first-pass verification and corrections.

Important corrections and caveats:
- The FlashAttention-3 canonical implementation is Dao-AILab/flash-attention; do not attribute it to the incorrect repository path.
- The Ragas repository moved from explodinggradients/ragas to vibrantlabsai/ragas.
- DSPy download counts and the cited F1 jump were not substantiated by the inspected primary source.
- SGLang, FlashAttention, Liger-Kernel and similar speed/memory numbers are setup-specific paper/project results, not universal guarantees.
- Anthropic's 40% tool-description result and contextual retrieval percentages are publisher-reported under their stated conditions, not independent replication.
- Some YouTube links have unconfirmed metadata or content; retain their pending status.
- Discovery tier/score is not an evidence grade. The reviewer must inspect the source and exact claim.

## Topic workstreams

### AI/ML research and infrastructure
Research inference engines, serving, quantization, context/RAG, agents, coding, training and evals. Keep source/version/hardware and benchmark methodology with every performance claim.

### Computer Vision
Define a task-specific dataset and split; pin model, preprocessing and runtime; measure mAP/F1/IoU or task-appropriate metrics alongside FPS, p95 latency, memory and dropped frames. Evaluate privacy and camera/device constraints. Do not claim a winner before a reproducible baseline.

### Roblox game development
Use Studio + trusted MCP client + Claude/GPT + Git/Rojo. Work in vertical slices, keep game authority on the server, validate every client request, isolate test DataStores, and gate Open Cloud production publishing. See the full [Roblox AI development and release guide](../game-development/ROBLOX_AI_DEVELOPMENT_AND_RELEASE_GUIDE.md).

### Steam and co-op
Separate lobby discovery from gameplay transport; test latency, disconnect/reconnect, host migration where relevant, invites, playtest access and release operations. See the Steam audit, playtest metrics and release checklist.

### Platform engineering
Keep the shared task contract, CI, docs, source ledger, security policy, artifact provenance and Vercel release process consistent across workstreams.

## Standard task brief

For every task, record objective, topic, allowed tools/files/services, input provenance, acceptance criteria, tests, time/token/API/retry/cost budgets, risk and approval policy, rollback plan, output artifact, exact command results and unresolved issues.

## Standard AI coding instruction

```text
Act as a repository engineering partner. Inspect the current repository
instructions, relevant code, docs and tests before proposing changes.
First return a concise architecture summary, unknowns, risks and a small plan.
Implement one vertical slice at a time. Preserve conventions and provenance.
Do not invent API behavior; cite official versioned documentation.
Add or update deterministic tests. Run the exact project checks and report
commands, exit status and failures. Review the diff for security, licensing,
data loss, secret leakage and scope creep. Never merge, publish, alter live
data, change permissions, spend money or perform destructive actions without
explicit human approval.
```

## Delivery sequence

1. Verify current collector run and run adapter against its artifact.
2. Integrate the OpenAI runner with the shared task contract; prove a complete bounded task and artifact verification.
3. Integrate the local Claude runner using the same contract.
4. Establish the first CV baseline and automated evaluation.
5. Extend the Roblox template with tested vertical slices and gated deployment.
6. Add Steam/co-op automation only after a testable local or partner sandbox exists.
7. Add observability and failure-derived evals across the workflows.
8. Run public-site accessibility, navigation, link and mobile checks.

## Release checklist

- [ ] Source and claim provenance recorded.
- [ ] Scope, tool allowlist, write paths and budgets explicit.
- [ ] Tests and independent checks pass.
- [ ] Secrets absent from source, logs and artifacts.
- [ ] Artifact can be inspected and reproduced.
- [ ] Human approval recorded for high-impact actions.
- [ ] Rollback and post-release smoke plan exist.
- [ ] Status documentation updated with run IDs and commit SHA.


## Bounded subagents and token efficiency

Use the supervisor-plus-specialists pattern defined in [Bounded Subagents and Token-Efficient Orchestration](BOUNDED_SUBAGENTS_AND_TOKEN_EFFICIENCY.md). The supervisor owns the task contract, state, budgets, and final decision; children receive only scoped context and permissions. Start with one agent and delegate only independent tasks. Initial concurrency ceiling is three, with no recursive spawning.

Token efficiency is achieved through deterministic preprocessing, selective file/line retrieval, artifact references instead of raw tool dumps, canonical-URL deduplication, compact typed handoffs, phase summaries, stable prompt/tool prefixes for cache reuse, and routing routine tasks to cheaper models. Preserve provenance, uncertainty, safety constraints, and test failures; never compress these away.

Every child task must specify acceptance criteria, allowed paths/tools, forbidden actions, budget, deadline, and required artifacts. Children cannot expand their own scope or budget. Use isolated branches/worktrees for code, separate implementation from verification, and retain human approval for merge, production publishing, destructive actions, paid compute, and permission changes.

Measure baseline versus delegated runs for task quality, total/cached tokens, cost, latency, tool calls, retries, duplicate work, and escaped defects. Delegation is retained only when quality does not regress and measured savings justify coordination overhead. This policy is a documented rollout target; it does not claim subagent runtime integration is already deployed.


## Subagent integration options

See [Subagent integration options and source review](../automation/SUBAGENT_INTEGRATION_OPTIONS.md) for the three reviewed references, routing decision, security gates and cost-measurement plan. Native ChatGPT/Codex subagents are distinct from the deterministic Python scout and from optional Claude-Code-to-OpenAI MCP bridges. Do not claim token savings without a measured baseline.


## Current execution evidence update — 31 December 2026

Scheduled collector run [52835436007](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007), attempt 2, completed validation (18 tests), package installation, collection and artifact upload. It discovered 80 candidates and inserted 43. Artifact [18347442127](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52835436007/artifacts/18347442127) contains CSV, SQLite and Markdown digest. The CSV has 43 RSS/Atom rows (36 arXiv, 3 Hugging Face Blog, 3 PyTorch Blog, 1 Simon Willison Weblog). LangChain feed parsing failed, vLLM returned 404, and four GitHub search batches returned 422.

The job's final legacy commit/push step failed because the run used older workflow commit `3887525bd54485c77ff5b449b0c6517d5514b0c6` and `main` had advanced to `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`; GitHub rejected the non-fast-forward push. Current `main` workflow is artifact-only with read-only contents permission. Do not add a force-push workaround. This is one successful collection/artifact attempt but not a clean job success or proof of recurring reliability.

OpenAI evidence: hosted smoke run [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438) authenticated and completed an allowlisted `read_file` tool call. A full coding task, reviewed patch, and acceptance evidence remain outstanding.



## Current execution evidence update — 1 January 2027

Main at the evidence snapshot is a630f0d9ad69699419e4501798d0a69244ccc2b2. Repository quality CI [53145301274](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145301274) passed. Vercel production deployment [53145033182](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145033182) built commit 694cc909, reported READY and aliased https://ai-optimization-field-guide.vercel.app. Subsequent main changes only refreshed generated context and backups.

PR #92 merged the partial Aiden Johnston creator-video research: six relevant transcript mirrors were reviewed at text level (days 72, 80, 84, 88, 90 and DARE/trial-Reels), plus one metadata-only day-147 post. The Instagram profile could not be enumerated and no original media was watched. The repository now contains a transcript evidence/rights pipeline, similar creator/video/account references, candidate tool/repository entries and license notes. No new tool was installed or adopted.

Blood v0.0.30 remains early pre-alpha and is not production-safe. Merged-only branch cleanup [53145301280](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145301280) deleted one proven-merged context-compaction branch and preserved 24 other non-main refs; at least 68 merged refs have been removed cumulatively. Context compaction [53145033164](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145033164) passed generation and quality dispatch; user-authored PR #96 passed the required pull_request check and published the root compact master plus five rolling snapshots. The original full master remains preserved.

The nightly AI research collector/review handoff and Roblox/Steam topic collection/review remain successful as recorded in the project history. The 54 Roblox/Steam records are still unverified candidates. OpenAI full provider-backed coding, real Computer Vision baselines, Roblox Studio runtime/publishing and Steamworks production integration remain unproven. Project Codex roles exist, but Codex review service usage limits prevented an independent bot review of PR #92; no native child-agent run is claimed here.


## Current execution evidence update — 1 January 2027

Main at the evidence snapshot is a630f0d9ad69699419e4501798d0a69244ccc2b2. Repository quality CI [53145301274](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145301274) passed. Vercel production deployment [53145033182](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145033182) built commit 694cc909, reported READY and aliased https://ai-optimization-field-guide.vercel.app. Subsequent main changes only refreshed generated context and backups.

PR #92 merged the partial Aiden Johnston creator-video research: six relevant transcript mirrors were reviewed at text level (days 72, 80, 84, 88, 90 and DARE/trial-Reels), plus one metadata-only day-147 post. The Instagram profile could not be enumerated and no original media was watched. The repository now contains a transcript evidence/rights pipeline, similar creator/video/account references, candidate tool/repository entries and license notes. No new tool was installed or adopted.

Blood v0.0.30 remains early pre-alpha and is not production-safe. Merged-only branch cleanup [53145301280](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145301280) deleted one proven-merged context-compaction branch and preserved 24 other non-main refs; at least 68 merged refs have been removed cumulatively. Context compaction [53145033164](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53145033164) passed generation and quality dispatch; user-authored PR #96 passed the required pull_request check and published the root compact master plus five rolling snapshots. The original full master remains preserved.

The nightly AI research collector/review handoff and Roblox/Steam topic collection/review remain successful as recorded in the project history. The 54 Roblox/Steam records are still unverified candidates. OpenAI full provider-backed coding, real Computer Vision baselines, Roblox Studio runtime/publishing and Steamworks production integration remain unproven. Project Codex roles exist, but Codex review service usage limits prevented an independent bot review of PR #92; no native child-agent run is claimed here.


## Blood language evaluation

Blood is tracked as an experimental systems-language candidate, not a replacement for the current Python/JavaScript/Luau stack. Its upstream project documents native/WebAssembly compilation, incremental checks, service-injected tests, property-based tests, finite-state model checking and structured concurrency. The upstream README labels it early pre-alpha, warns of known ownership-checker gaps and says outside pull requests are not accepted. No compiler/toolchain or dependency has been installed and no Blood code has been executed. See [the Blood integration assessment](BLOOD_LANGUAGE_INTEGRATION.md) for version pinning, license, security, benchmark and adoption gates.
