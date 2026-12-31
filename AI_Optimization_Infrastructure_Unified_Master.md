# AI Optimization Infrastructure — Unified Master File

**Project:** Workflow  
**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure  
**Live portal:** https://ai-optimization-field-guide.vercel.app  
**Last consolidated:** 2026-12-31  
**Purpose:** This is the single source of truth for the project’s purpose, decisions, current state, lessons, execution rules, and roadmap. Update this file whenever a material project decision, implementation, test, failure, or release occurs.

---

## 1. Executive summary

Build a dependable, low-maintenance AI automation infrastructure that researches, evaluates, and helps execute workflows across the project’s target topics—especially Roblox game development/deployment and Steam “friendslop” game discovery/development—while also improving the AI systems used to do that work.

The project is not simply a collection of prompts or agents. It is intended to become a governed system that:
- discovers useful tools, repositories, articles, videos, techniques, and opportunities;
- filters and verifies findings before adoption;
- converts validated findings into reusable workflows and implementation tasks;
- uses deterministic automation wherever possible and AI agents only where they add measurable value;
- tests outputs and changes continuously;
- records evidence, decisions, costs, failures, and results;
- publishes understandable documentation through GitHub and the live portal.

**Current reality:** The GitHub repository, documentation, subagent configuration/scout architecture, CI checks, and Vercel portal have been implemented and released in stages. The latest release evidence available in this project context confirms successful main-branch quality checks, successful Vercel production deployment, and HTTP 200 smoke checks for the portal and its key assets. This does **not** prove that every planned collector, game-development automation, external integration, or autonomous overnight process is running in production.

---

## 2. End goal and success criteria

### End goal

A practical AI-powered automation system that can continuously research and improve workflows, then reliably assist with real work in the selected domains:

1. **Roblox:** research, prototype planning, scripting assistance, testing, asset/workflow discovery, and deployment/release support.
2. **Steam / friendslop:** identify promising games and patterns, analyze mechanics and market signals, support ideation and production workflows, and help automate repeatable development tasks.
3. **AI infrastructure:** improve agent routing, context handling, retrieval, coding, evaluation, observability, and deployment so the above workflows become more reliable and economical.

### Success criteria

- Reproducible workflows with clear inputs, outputs, owners, and failure handling.
- Verified sources, with claims separated from hypotheses and unverified candidates.
- Automated tests and CI gates before merge or deployment.
- Measured quality, latency, token use, and cost—not assumed improvements.
- Safe credential handling and least-privilege permissions.
- Human approval for merges, production releases, destructive actions, and sensitive permission changes.
- A readable portal and one maintained master record.
- Demonstrable end-to-end automation for at least one Roblox workflow and one Steam/game-research workflow.

---

## 3. Architecture: the six optimization layers

1. **Inference routing:** choose hosted or local models based on task quality, latency, cost, context length, and privacy. Candidate technologies include SGLang, vLLM, and llama.cpp. Do not deploy a serving stack until hardware and workload justify it.
2. **Retrieval / RAG:** combine keyword retrieval (BM25) and embeddings, then rerank. Keep source URLs, timestamps, provenance, and evidence status with every finding.
3. **Orchestration and context hygiene:** prefer deterministic routing, chaining, bounded parallel work, checkpointing, and compact handoffs. Use autonomous loops only for tasks that genuinely need exploration.
4. **Coding pipeline:** use repository instructions, small scoped changes, tests-first where practical, isolated branches/worktrees, independent review, and CI.
5. **Prompt/model optimization:** evaluate prompt compilation or fine-tuning only after a stable baseline and sufficient task data exist.
6. **Evaluation and observability:** record traces, model/provider usage, cost, latency, tool calls, task outcomes, and regressions. Turn real failures into a growing evaluation suite.

The six layers are a design blueprint, not a claim that every component is currently deployed. Adopt tools only after a project-specific evaluation.

---

## 4. What has been done

### Repository and governance
- Established the GitHub project repository: `sadeque-lang/ai-optimization-infrastructure`.
- Organized project work around a maintained master record, documentation, workflows, and a user-facing portal.
- Main-branch protection and PR-based changes were requested and used. Direct updates to protected main were rejected, so changes were routed through pull requests.
- Safety-related work and CI checks have been incorporated into the project workflow.

### Subagents and bounded research
- **PR #41:** bounded subagent architecture merged.
- **PR #42:** delegation contracts, usage ledger, and portal UX merged.
- **PR #43:** onboarding/history updates merged.
- **PR #44:** specialist Codex roles, deterministic research scout/worker, tests, and documentation merged.
- The deterministic Python scout is metadata triage. It does not call an LLM, spawn provider subagents, or consume provider tokens.
- Native ChatGPT/Codex subagents are distinct product capabilities. Repository `.codex` configuration applies to supported Codex clients, not automatically to ChatGPT web.
- A community Claude-Code-to-OpenAI bridge was reviewed and documented as an optional candidate, not installed or activated.

### Sources reviewed for subagents
- Official ChatGPT Learn subagent guide: https://learn.chatgpt.com/docs/agent-configuration/subagents?surface=app
- Community bridge: https://github.com/Wally-Ahmed/gpt-subagents-api
- Secondary Codex guide: https://www.codex-docs.com/en/docs/agent-configuration/subagents

**Decision:** prefer native ChatGPT/Codex subagents where available; retain deterministic scout for cheap, predictable triage; do not adopt the community bridge without a security and cost pilot. Subagents can increase total tokens and cost. No token savings are assumed.

### Documentation and portal
- Added `docs/automation/SUBAGENT_INTEGRATION_OPTIONS.md`.
- Updated the repository master bundle, project history/audit, docs index, and portal content.
- Added portal Q&A and source links for subagent options.
- **PR #45:** added release evidence to project history and corrected the portal’s quality-check link; merged.
- Stable production portal: https://ai-optimization-field-guide.vercel.app

### Latest verified release evidence
- PR #44 merged as `8e8d0b1f315e1ae6b497ded4c1b54ebb3acd3fdd`.
- PR #45 merged as `84b19953e6a6e0fccaa7a24b8c607ffee1d7ea31`.
- PR #44 quality run `53006568971`: success.
- PR #45 quality run `53006876682`: success.
- Main quality run `53006980844`: success.
- Production Vercel run `53006980852`: success.
- Portal smoke checks returned HTTP 200 for `/`, `/portal-data.js`, and `/app.js`.
- Portal data was checked for the new source references and documentation link.
- Production deployment URL recorded at release time: https://ai-optimization-field-guide-5zebs8e4h-azman-sadeque.vercel.app; stable alias remains the portal URL above.

---

## 5. What worked, how, and why

| What worked | How it was done | Why it worked / lesson |
|---|---|---|
| Protected-main workflow | Use feature branches and pull requests | Governance prevented unreviewed direct changes. |
| CI-backed changes | Run quality checks on PRs and main | Failures are caught before production. |
| Staged release evidence | Record merge SHAs, run IDs, deployment, and smoke checks | The project can distinguish a successful build from a verified release. |
| Bounded specialist roles | Define narrow agent responsibilities and output contracts | Smaller tasks are easier to review and reconcile. |
| Deterministic scout | Use Python metadata triage instead of an LLM for first-pass filtering | Predictable, inexpensive triage without provider token usage. |
| Portal data separation | Load portal content from its data asset | Content can be checked independently from the page shell. |
| Explicit subagent decision rules | Separate ChatGPT, Codex, bridge, and deterministic scout | Avoids confusing product capabilities with repository automation. |

---

## 6. What did not work / risks / why

This section records known constraints and design risks. It does not imply that every risk caused a production outage.

1. **Direct push to protected main did not work.** The branch protection rule rejected it. The correct route was a feature branch, PR, CI, review, and merge.
2. **A reviewer found a large-string allocation risk in the scout’s JSON serialization.** It was fixed by validating nested strings/keys before encoding and adding a regression test. Lesson: validate untrusted input before expensive serialization.
3. **Subagents do not automatically save tokens.** Parallel agents make additional model/tool calls and add coordination overhead. Keep them only when measured quality or elapsed-time gains justify total cost.
4. **The Python scout is not an autonomous research agent.** It is deterministic metadata triage and does not verify source claims, browse the web as an LLM, or execute game-development tasks.
5. **The community `gpt-subagents-api` bridge is not production-approved.** It requires Node and an OpenAI API key; repository claims about secret sanitization are best-effort. No independent security audit or benchmark was established. It remains uninstalled and untrusted pending review.
6. **Codex project roles do not configure ChatGPT web.** Client capabilities and availability differ. Child agents inherit parent permissions; role instructions do not create a separate OS sandbox.
7. **Collector configuration/code in the original bundle is not proof of a running collector.** A GitHub Actions workflow, source file, and schedule must be present in the live repository and its run history must show successful executions before calling it operational.
8. **A passing website deployment does not prove domain workflows are automated.** Portal availability, collector execution, Roblox automation, Steam research, and game publishing are separate acceptance tests.
9. **The original bundle’s “verified sources” and quantitative claims need ongoing revalidation.** Treat them as recorded source entries, not universal guarantees. Recheck publication dates, methods, workload fit, licensing, and reproducibility before adoption.
10. **Credential exposure is a critical risk.** A previous OpenAI API key was revoked. Never reuse it, paste secrets into chat, or commit keys. Use repository/environment secret stores and rotate any credential that may have been exposed.

---

## 7. How the system should execute

### Standard workflow

1. **Define the task:** objective, domain, acceptance criteria, constraints, risk level, and budget.
2. **Research:** collect official documentation, repositories, papers, videos, and practical reports. Preserve source URLs and dates.
3. **Triage:** deterministic filters remove duplicates and irrelevant items; assign provisional evidence status.
4. **Verify:** inspect primary sources, reproduce claims where feasible, check license/security/maintenance, and label findings:
   - `candidate_unverified`
   - `source_verified`
   - `tested`
   - `adopted`
   - `rejected`
5. **Plan:** split independent work into bounded tasks. Give each worker a single deliverable and explicit file/area ownership.
6. **Implement:** make small branch-scoped changes; do not let multiple agents edit the same file concurrently.
7. **Test:** run unit, integration, security, and task-outcome evaluations relevant to the change.
8. **Review:** independent reviewer checks correctness, scope, security, evidence, and documentation.
9. **Merge/deploy:** PR, required checks, approval, merge, production deploy.
10. **Verify:** check workflow run status, deployed endpoints, and real task behavior.
11. **Record:** update this file with what changed, what failed, evidence, costs, and next actions.

### Agent roles
- **Planner / coordinator:** decomposes work, sets acceptance criteria, reconciles outputs.
- **Research scout:** discovers and triages candidate sources; does not certify truth.
- **Research verifier:** checks claims against primary sources and records evidence.
- **Implementer:** owns a narrow code or documentation change.
- **Reviewer / tester:** independently checks tests, security, regressions, and acceptance criteria.
- **Publisher:** prepares approved documentation/site changes and verifies deployment.

Keep one editor per file where possible. Use compact handoffs, references instead of copying long context, strict step/search limits, and a shared usage ledger. Parent session retains responsibility for reconciliation and final decisions.

### Cost and token controls
- Start with deterministic scripts, cached results, and narrow retrieval.
- Send only relevant excerpts to each agent.
- Set explicit limits for agent count, steps, searches, retries, time, and spend.
- Avoid duplicate research and repeated full-repository context.
- Log input/output/cached tokens, provider cost, latency, tool calls, and outcome when available.
- Compare against a single-agent baseline. Do not report savings without measurement.

### Safety gates
- Never put API keys, passwords, cookies, or private tokens in prompts, source files, logs, or commits.
- Use least-privilege, dedicated credentials stored as GitHub/Vercel secrets or the relevant secure provider store.
- Pin third-party dependencies/commits and inspect code, license, permissions, and data egress.
- Use synthetic secret canaries to test redaction.
- Keep external execution in a disposable/isolated environment; process isolation is not automatically an OS sandbox.
- Require human approval for merges, production deploys, destructive actions, and permission changes.

---

## 8. What still needs to be done

### Priority 0 — establish an accurate operational baseline
- Audit current main branch, workflows, secrets references, branch rules, Vercel project settings, and recent run history.
- Confirm which collector scripts/configs actually exist in the repository and whether scheduled runs succeed.
- Create a clear status matrix: implemented, tested, deployed, scheduled, monitored, or not started.
- Confirm no revoked or exposed credentials remain in active configuration or history; rotate as needed.

### Priority 1 — reliable research pipeline
- Build/verify collectors for GitHub, arXiv, official blogs/RSS, and YouTube/public sources.
- Add rate limits, retries/backoff, timeout handling, cache/state, deduplication, provenance, and structured logs.
- Do not promise reliable Instagram collection; public indexing/mirrors are fragile and may be unavailable.
- Add evidence verification and human review before candidates enter the trusted knowledge base.
- Run a dry-run, then controlled scheduled runs; inspect actual artifacts and workflow logs.

### Priority 2 — domain workflows
**Roblox**
- Define one initial end-to-end use case (for example, research-to-prototype or issue-to-tested-script).
- Add source discovery, project templates, Luau lint/test checks, Studio/manual validation requirements, and deployment/release checklist.
- Do not claim full Roblox publishing automation until authenticated publishing and rollback are tested.

**Steam / friendslop**
- Define measurable discovery criteria (co-op mechanics, player signals, update cadence, reviews, pricing, genre tags).
- Collect public metadata from permitted sources, preserve timestamps, and separate observations from interpretation.
- Build a research-to-game-design brief workflow, then a prototype backlog and test loop.
- Do not infer market success from one metric or a single source.

### Priority 3 — evaluations and observability
- Add 20–50 representative tasks based on real failures and target-domain workflows.
- Grade outcomes, not just generated text.
- Track task success, regression rate, source accuracy, latency, tokens, cost, and human correction rate.
- Gate changes on relevant tests and documented thresholds.

### Priority 4 — production automation
- Add schedules only after manual/dry-run success.
- Use bounded intervals and concurrency; avoid unnecessary always-on compute.
- Add failure notifications, run summaries, retry limits, and recovery procedures.
- Ensure site content is generated from or synchronized with the repository source of truth.

---

## 9. Next execution sequence

1. **Audit first:** inspect current repo and workflow state; do not assume the earlier collector blueprint is already active.
2. **Reconcile docs:** make this file the canonical project record and link to it from the docs index and portal.
3. **Verify collector:** run tests and dry-run; fix failures; verify output artifacts and deduplication.
4. **Schedule cautiously:** enable one controlled nightly run; monitor at least several successful cycles before expanding sources.
5. **Choose one Roblox workflow and one Steam research workflow:** define inputs, outputs, acceptance tests, and manual approval boundaries.
6. **Implement one vertical slice at a time:** research → verify → plan → execute → test → report.
7. **Measure agent value:** compare bounded subagent execution with a single-agent baseline before increasing delegation.
8. **Publish:** update docs/portal through PR; require CI; merge; verify production endpoints and actual content.
9. **Review weekly:** prune stale sources, check failures/costs, update roadmap, and record decisions here.

---

## 10. Deployment and operator runbook

### GitHub change path
- Create a focused feature branch.
- Make one logical change with tests and documentation.
- Run local checks and inspect the diff.
- Open a PR with purpose, risk, test evidence, and rollback note.
- Resolve review threads and wait for required CI.
- Merge only after approval and green checks.
- Confirm main-branch workflow and deployment results.

### Vercel release path
- Confirm the intended project and production branch.
- Let the repository’s configured integration build the PR preview.
- Inspect the preview and key assets.
- Merge approved changes.
- Confirm production deployment success.
- Smoke-test `/`, `/portal-data.js`, and `/app.js` (plus any changed routes/assets).
- Check that the stable alias points to the new deployment.

### Collector path (only if present and verified in repo)
- Run tests.
- Run `python overnight_collector-v2.py --config collector_config-v2.json --dry-run --verbose`.
- Inspect scanned/accepted counts and logs.
- Run a non-dry controlled collection.
- Confirm CSV/database/digest outputs and deduplication.
- Only then enable scheduled GitHub Actions execution.
- Verify each scheduled run and commit; do not treat a configured cron as proof of successful operation.

### Rollback
- Stop or disable the failing schedule/workflow.
- Revert the offending PR or deploy the last known-good commit using the approved repository process.
- Preserve logs and failed artifacts for diagnosis.
- Record root cause and add a regression test before re-enabling.

---

## 11. Research library and tool-selection policy

The original master bundle contains a 39-entry open-access source catalogue across agent workflows/context, inference/local serving, training/kernels/RL, AI coding/MCP, and RAG/evaluation/LLMOps. Preserve the catalogue in repository research data if it remains useful, but this unified file is the operational summary.

Candidate tools mentioned in the project blueprint include:
- Orchestration: LangGraph.
- Inference: SGLang, vLLM, llama.cpp.
- Retrieval: embeddings, BM25, rerankers.
- Prompt optimization: DSPy / GEPA.
- Fine-tuning: Unsloth, Axolotl, related kernels.
- Evaluation: Promptfoo, Ragas, DeepEval, lm-evaluation-harness.
- Observability: Langfuse / OpenTelemetry.
- Agent execution: native ChatGPT/Codex subagents where available; deterministic Python workers for predictable tasks.

These are candidates, not blanket endorsements. Select based on reproducible benchmarks, workload fit, maintenance, security, licensing, infrastructure requirements, and total cost.

---

## 12. Decision log

- **Use GitHub as the implementation source of truth.** Keep code, workflows, docs, tests, and release evidence versioned.
- **Use PRs for protected main.** Do not bypass branch protection.
- **Prefer deterministic automation first.** Use agents for ambiguity, synthesis, or parallel independent work.
- **Keep Python scout model-free.** It is cheap triage, not a substitute for source verification.
- **Treat native subagents and third-party bridges separately.** Do not assume configuration or permissions transfer across clients.
- **Do not adopt `gpt-subagents-api` yet.** Require a security, dependency, data-egress, and cost pilot.
- **Do not claim token savings without telemetry.**
- **Do not call a workflow operational until real successful runs and outputs are verified.**
- **Keep human approval at high-impact boundaries.**

---

## 13. Current status snapshot

| Area | Status supported by available evidence |
|---|---|
| GitHub repository and PR workflow | Implemented and used |
| Main protection | Previously confirmed active; recheck during future audit |
| Bounded subagent architecture | Merged |
| Codex specialist role files | Merged |
| Deterministic research scout/worker | Merged; model-free behavior documented |
| Subagent integration research | Documented |
| Third-party OpenAI bridge | Reviewed as candidate only; not installed |
| CI quality checks | Latest recorded main checks passed |
| Vercel production portal | Latest recorded deployment passed; smoke checks HTTP 200 |
| Master documentation / history | Updated through PR #45; this file consolidates it |
| Nightly collector | Not established as operational by the available release evidence; verify repo and run history |
| Roblox end-to-end automation | Roadmap / not yet evidenced as complete |
| Steam/friendslop end-to-end automation | Roadmap / not yet evidenced as complete |
| Measured token/cost savings | Not established; telemetry and baseline required |

---

## 14. Update template

Append or revise this record after each material change:

- **Date / PR / commit:**
- **Goal:**
- **Changes made:**
- **Files/workflows affected:**
- **Tests and evidence:**
- **Deployment and smoke-check evidence:**
- **What worked:**
- **What failed and root cause:**
- **Security/cost impact:**
- **Decision (adopt / defer / reject):**
- **Next action / owner:**

**Rule:** state only what the evidence supports. Distinguish planned, implemented, tested, deployed, and operational. This document is the canonical summary; detailed source code and specialist guides remain in their relevant repository files.

---

## 16. Automated context compaction, history and backups

**Execution location:** GitHub Actions (not browser-side JavaScript). The live portal links to the workflow; it never receives a GitHub write token.

**Schedule:** every 15 minutes, plus manual dispatch and relevant pushes to `main`. The run is idempotent: unchanged source documents produce no commit and no PR.

**What it does:**
1. Reads the canonical architecture bundle, project history, repository audit, topic roadmap, adapter status, and Roblox/Steam/Computer Vision workstream documents.
2. Builds a compact, deterministic snapshot with source digest, repository revision, implementation boundaries, latest history, and next actions. This is source-preserving compaction, not an AI-generated rewrite or a claim verifier.
3. Updates this unified master file only when source inputs change.
4. Saves the previous version before replacement and retains the five newest backups under `backups/master-context/`.
5. Opens a focused pull request for review. It never writes directly to protected `main`, auto-merges, changes secrets, or deploys production.

**Operator entry:** GitHub → Actions → “Context compaction and master backup” → Run workflow. The portal will link to this page. A PR must pass the repository quality checks and receive the required human approval before the updated master file becomes the default-branch version.

**Recovery:** restore any dated file from `backups/master-context/` in a normal PR. Backups are versioned with the rest of the repository. The rolling five-file retention applies to this backup folder only; Git history remains the longer-term audit trail.

**Limitations:** GitHub scheduled runs can be delayed or skipped during service load. A 15-minute schedule is a target cadence, not a real-time guarantee. If the GitHub Actions setting that permits workflows to create pull requests is disabled, the run will report that failure and leave the generated branch available for manual PR creation.

<!-- AUTO-CONTEXT:BEGIN -->
<!-- AUTO-CONTEXT:END -->


## 17. Domain intake, Computer Vision and OpenAI runner validation — 31 December 2026

- PR #53 (superseding closed PR #50) adds separate Roblox/Luau and Steam/co-op public GitHub discovery, isolated from the AI-only collector relevance filter. It preserves query provenance, routes `topic:coop` and `friendslop` to Steam/co-op, and sends snapshots to the review-only adapter. It is stacked on PR #48. Repository quality CI [53013497727](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53013497727) passed; no hosted collector/review handoff is yet verified.
- PR #51 adds a deterministic multi-label classification evaluator and a real-time gesture-recognition benchmark contract. CI run [53013302884](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53013302884) passed. The fixtures are synthetic; no real dataset/model baseline is claimed.
- PR #52 adds mocked OpenAI runner integration tests for the read/patch/test/awaiting-review loop and the final-test invalidation rule. CI run [53012911302](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53012911302) completed successfully, including Python tests, JSON, website JavaScript and portal validation. No live API coding task is claimed.
- PRs #46–#49, #51–#53 remain open and unmerged; PR #50 was closed as superseded. No new changes are live on the production site; main and production remain unchanged. Human approval is required before merge/release.
- Manual hosted Actions dispatch remains outstanding; the connected GitHub controls available in this session expose run inspection but not workflow dispatch.


## 18. Computer Vision dataset candidates — 31 December 2026

HaGRID/HaGRIDv2 is the preferred static-gesture candidate pending review of its specific license PDF and storage approval. The official repository reports 1,086,158 FullHD images, 33 classes, 1.5 TB and a 76/9/15 subject-ID split; the 512px variant is 119.4 GB. Qualcomm Jester has 148,092 12-FPS video clips and is stated to be for research purposes. EgoHands can support hand localization, not gesture classification. No dataset download or real model benchmark has occurred. See [Computer Vision evaluation protocol](docs/research/COMPUTER_VISION_EVALUATION.md).


### Topic-routing correction — 31 December 2026

PR #53 preserves GitHub search-query provenance and explicitly routes `topic:coop` and `friendslop` results to Steam/co-op, with regression coverage. Its repository-quality CI passed; it remains stacked on PR #48 and no hosted collector/review run is claimed.


### GitHub search query smoke test — 31 December 2026

All nine configured Roblox/Steam GitHub search forms were accepted and returned up to eight candidate repositories each. Narrower Luau/Rojo and Steamworks C#/C++ queries also returned candidates. Broad multiplayer/co-op tags are noisy; candidates remain unverified and no repositories were cloned or executed. This does not prove the scheduled collector-to-review workflow is operational.
