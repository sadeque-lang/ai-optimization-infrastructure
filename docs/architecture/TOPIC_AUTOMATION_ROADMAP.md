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
| 4. Planning | Convert a task into bounded steps, expected outputs and acceptance criteria | Plan is inspectable; require approval for high-impact actions |
| 5. Execution | Call topic-specific tools and adapters | Allowlisted tools only; timeouts, retries, budgets and idempotency |
| 6. Verification | Tests, schema checks, builds, benchmark metrics and source checks | Independent deterministic gates; model self-approval is not sufficient |
| 7. Review and release | Package diffs, reports and evidence | PR/artifact first; human approval before merge, publish, spend or destructive action |
| 8. Observability | Record run ID, task ID, model, prompt version, tool calls, duration, cost, outputs and failures | Redact secrets; preserve enough evidence to reproduce and debug |

### Shared task contract

Every task should carry:

- `task_id`, `topic`, `objective`, `priority`, `created_at`.
- `input_refs` with immutable file/source identifiers and versions.
- `acceptance_criteria` and required verification commands/metrics.
- `allowed_tools`, `write_scope`, `network_policy`, `budget_limit`, `timeout`.
- `approval_policy` and `risk_level`.
- `status`, `attempt`, `artifact_refs`, `failure_class`, `run_trace_ref`.

Use explicit states: `queued` → `validated` → `planned` → `running` → `verifying` → `awaiting_review` → `completed`. Failures become `retryable_failed` or `blocked`; never silently mark a task complete.

## 3. Topic systems and first useful outcomes

### A. AI/ML research and optimization

**Inputs:** RSS/Atom, arXiv, GitHub, trusted source registry, benchmark reports and explicit research questions.  
**Automation:** collect → normalize/deduplicate → topic classify → extract claims and methods → link exact sources → flag missing evidence → draft a cited digest → propose experiments/issues.  
**Outputs:** research snapshots, claim ledger updates, cited summaries, experiment proposals and benchmark records.  
**Verification:** schema and URL checks, deduplication tests, citation/source existence, explicit separation of primary/secondary/unverified evidence, and reproducible benchmark metadata.  
**Autonomy boundary:** agents can draft classifications and summaries; a human verifies claims before a source is promoted or a recommendation is treated as established fact.

### B. Computer Vision

**Inputs:** approved datasets, model/checkpoint references, task definition, hardware profile and representative clips/images.  
**Automation:** dataset/license manifest → preprocessing validation → baseline selection → repeatable evaluation → latency/resource profiling → failure-case clustering → report.  
**Outputs:** reproducible experiment bundle, metrics, confusion/error samples and next-experiment proposals.  
**Verification:** fixed splits/seeds, dataset license and provenance, model/checkpoint hashes, metric definitions, hardware/runtime record, and comparison against a baseline.  
**Autonomy boundary:** no private footage upload or paid GPU provisioning without explicit approval; no claim of a benchmark without a completed reproducible run.

### C. Roblox

**Inputs:** Rojo/Luau repository, issue/task specification, pinned toolchain and development place when available.  
**Automation:** inspect → plan → patch scripts/config → lint/type/build → unit/integration test where available → package artifact → PR.  
**Outputs:** reviewed code diffs, build artifact, test report, security checklist and reproducible issue summary.  
**Verification:** Luau lint/type checks, Rojo build, remote validation tests, persistence/reconnect tests and multiplayer tests where the platform test environment permits.  
**Autonomy boundary:** development-only changes by default; never publish a place, alter live DataStores or insert unreviewed third-party assets automatically.

### D. Steam/co-op

**Inputs:** game repository, design constraints, playtest feedback, crash/performance data and Steamworks configuration references.  
**Automation:** triage feedback → cluster issues → draft design/code/test changes → build/package → offline smoke checks → playtest report.  
**Outputs:** PRs, build artifacts, feedback summaries, release-readiness checklist and experiment recommendations.  
**Verification:** build/test results, reconnect/session tests, crash and performance metrics, controller/input checks and evidence from external playtests.  
**Autonomy boundary:** no SteamPipe upload, store-page change, public release or partner-account operation without explicit approval.

## 4. Recommended implementation sequence

### Phase 0 — Protect the control plane

- Protect `main`; require PRs and passing repository quality checks.
- Keep workflow permissions least-privilege and pin third-party Actions by immutable SHA.
- Keep secrets in GitHub Actions secrets; never print or export them into artifacts.
- Require review for production deployment, paid compute, publishing, destructive operations and permission changes.
- Add a rollback path and retain run/artifact references.

**Exit criteria:** a direct push to `main` is blocked; a PR with failing required checks cannot merge; a passing PR can merge through the intended review process.

### Phase 1 — Shared automation core

Build a small Python package rather than a large agent framework:

- typed task schema and validation;
- topic registry and deterministic router;
- run state and checkpoint/artifact manifest;
- allowlisted tool interface;
- bounded retries, timeouts and budget enforcement;
- structured event log with secret redaction;
- verifier interface and human approval gate;
- local dry-run mode and CI tests.

**Exit criteria:** a fixture task runs end-to-end without network access, persists state, rejects invalid scope, recovers from a simulated transient failure, and produces an artifact manifest with exact verification outcomes.

### Phase 2 — First production-like vertical slice: research intelligence

Build on the existing collector (do not replace it):

1. Collect public sources into a versioned snapshot.
2. Normalize and deduplicate by canonical URL and source identity.
3. Route items into the project's explicit topic taxonomy.
4. Generate claim-level candidate summaries with source links.
5. Run structural and citation checks.
6. Produce a digest and proposed follow-up tasks.
7. Upload a run artifact; do not auto-commit research or upgrade source trust labels.

**Exit criteria:** three consecutive scheduled runs complete; no malformed rows or duplicate IDs; every digest item has a resolvable source; failures are classified and visible; model-generated claims remain marked as candidates until reviewed.

### Phase 3 — Topic adapters

Implement CV, Roblox and Steam adapters one at a time against the shared task contract. Each adapter gets its own acceptance tests and a representative benchmark before being enabled for unattended scheduled work.

### Phase 4 — Evaluation-driven optimization

- Create a small gold task set per topic from real repository tasks and known failures.
- Compare model/tool routes on success rate, quality, latency, cost and retry rate.
- Add trajectory/tool-use evaluation, not only final-answer scoring.
- Optimize prompts/routing only when a measured baseline exists.
- Keep model versions and prompt versions in each run record.

### Phase 5 — Controlled autonomy

Only after the previous phases pass:
- allow low-risk, reversible tasks to run on schedules;
- create branches and draft PRs automatically;
- require human review for merges and all external side effects;
- use circuit breakers for repeated failures, budget exhaustion or anomalous outputs.

## 5. First engineering slice

The first implementation should be the shared task contract and deterministic local runner. It should not yet call a model or arbitrary tools. This gives the project a testable control plane before adding model behavior.

Suggested package layout:

```text
src/aiopt/automation/
  __init__.py
  models.py        # task, policy, state, artifact manifest
  router.py        # deterministic topic routing
  state.py         # checkpoint/state transitions
  tools.py         # allowlisted tool registry
  runner.py        # bounded orchestration
  verify.py        # verifier contract
  events.py        # structured redacted run events
tests/automation/
  test_models.py
  test_router.py
  test_state.py
  test_runner.py
```

The first vertical slice must prove:
- invalid tasks are rejected before execution;
- a task cannot call a tool outside its allowlist;
- timeout and retry counts are bounded;
- state transitions are valid and persisted atomically;
- secret-like values are redacted from logs;
- verification failure cannot produce a completed status;
- no merge, publish, payment, account mutation or destructive action exists in the initial tool registry.

## 6. Metrics and go/no-go gates

Track per topic and per model route:

- task success rate and independently verified success rate;
- acceptance-test pass rate;
- citation/source validity (research);
- quality metrics and p50/p95 latency (CV);
- build/test pass rate and escaped defects (Roblox/Steam);
- retries, blocked tasks and recovery success;
- median/p95 duration and cost per successful task;
- human review time and rejection/rework rate.

Do not optimize only for throughput or number of completed tasks. A fast incorrect result is a failure.

## 7. Risks and known constraints

- GitHub Actions are ephemeral runners, not persistent workers.
- A previous Hugging Face Jobs attempt returned HTTP 402; no paid/persistent VM is assumed.
- The OpenAI workflow has only a hosted API/tool-call smoke proven so far, not a complete coding task.
- The collector's discovery score is heuristic triage, not source verification.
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
