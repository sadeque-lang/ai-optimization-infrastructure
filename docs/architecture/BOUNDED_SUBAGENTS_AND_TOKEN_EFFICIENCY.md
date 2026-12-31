# Bounded Subagents and Token-Efficient Orchestration

**Status:** Architecture and rollout specification; not a claim that multi-agent execution is already deployed.
**Applies to:** Research collection/review, coding, Computer Vision, Roblox, Steam/co-op and platform operations.

## Goals

Add subagent delegation where it reduces wall-clock time or improves independent verification, while controlling total tokens, cost, latency, duplicated work, and failure surface. Optimize verified outcome per dollar and per token, not agent count.

## 1. Default architecture: supervisor + bounded specialists

One supervisor owns the task contract, state, budget, and final decision. Delegate only well-scoped, independent work:

| Role | Responsibility | Allowed output |
|---|---|---|
| Supervisor / planner | Decompose, assign, track budgets, resolve conflicts, assemble result | Typed plan and final decision |
| Research scout | Find candidate sources and extract claims/provenance | Short source records with URLs and evidence labels |
| Code implementer | Make a scoped change on an isolated branch/worktree | Patch, changed-file list, test evidence |
| Test / verification agent | Independently inspect acceptance criteria and run permitted checks | Pass/fail matrix and reproduction steps |
| Security reviewer | Inspect trust boundaries, secrets, permissions, unsafe actions | Severity-ranked findings |
| Documentation agent | Convert verified outcomes into concise docs and changelog | Documentation patch tied to evidence |

Do not spawn every role for every task. Start with one agent. Add parallel agents only when subtasks are independent and expected value exceeds coordination overhead. For code changes, prefer one implementer plus one independent verifier; never have multiple agents edit the same files concurrently.

### Delegation rules

1. Supervisor creates one immutable task envelope: objective, acceptance criteria, allowed paths/tools, forbidden actions, deadline, token/cost ceiling, and required artifacts.
2. Each child receives only task-relevant excerpts, file paths, and compact prior findings—not the full conversation or repository.
3. Children work in isolated worktrees/branches or read-only mode. Never share mutable state without explicit locking.
4. Each child returns a compact structured handoff: result, evidence, files/URLs, tests, uncertainty, blockers, and token usage.
5. Supervisor validates outputs against the task contract; a verifier must not merely repeat the implementer's reasoning.
6. Conflicts and unsupported claims are escalated, not averaged. Human approval remains mandatory for merge, production publishing, destructive actions, paid compute, and permission changes.

## 2. When to delegate

**Good candidates:** independent source verification, separate workstream research, parallel test suites, security review, documentation after code is verified, and independent analysis of different modules.

**Keep single-agent/deterministic:** simple edits, linear tasks, shared-file migrations, exact calculations, routine formatting, collector execution, release gates, and operations where ordering or shared state matters.

Start with at most 3 concurrent children. Raise the limit only after measuring completion rate, duplicate work, token spend, and latency. Each child gets at most 1 retry; the supervisor owns retry policy. No recursive spawning by child agents.

## 3. Token and context budget policy

Use explicit per-task budgets and stop conditions. Suggested starting defaults (tune from measured traces):

| Work type | Supervisor | Each child | Max children |
|---|---:|---:|---:|
| Small repo change | 4k tokens | 3k | 1 |
| Research / comparison | 5k | 4k | 3 |
| Multi-module implementation | 6k | 5k | 3 |
| Security / release audit | 5k | 3k | 2 |

These are planning caps, not measured model limits or billing guarantees. Record actual input/output tokens, cached tokens, tool calls, wall time, and cost where provider telemetry exposes them. Stop or request approval before exceeding the task ceiling.

### Context selection

- Load task envelope and relevant repository instructions first.
- Retrieve only relevant files and line ranges. Prefer symbol/heading search over dumping full files.
- Send file paths, hashes/commit IDs, and concise excerpts instead of copying whole documents.
- Keep bulky tool output in artifacts; pass a short preview plus artifact reference.
- Summarize at phase boundaries: decisions, evidence, unresolved risks, current state, next action.
- Do not repeat the master prompt, source catalogue, or repository map in every child context.
- Keep stable system instructions and tool ordering; put changing task data at the end to improve prefix-cache reuse where supported.
- Deduplicate sources by canonical URL/content hash before assigning research work.
- Avoid asking multiple agents the same broad question. Give each a distinct hypothesis or acceptance criterion.

### Prompt and output compression

Require typed, concise handoffs containing only:
- status: done / partial / blocked / failed
- conclusion (maximum 5 bullets)
- evidence (URLs, file paths, line ranges, run IDs)
- tests/checks (command and result)
- risks/unknowns
- changed files
- token/tool usage when available

Never compress away provenance, safety constraints, test failures, or uncertainty. Summaries are pointers, not replacements for source evidence.

## 4. Model routing

Route by task difficulty and risk, not brand loyalty:

- Deterministic scripts first for parsing, deduplication, hashing, validation, routing, formatting, and state transitions.
- Small/low-cost model for classification, extraction, short summaries, and routine documentation drafts.
- Strong reasoning/coding model for architecture decisions, difficult debugging, and implementation planning.
- Independent model or separate context for high-impact review when practical.
- No model call for work a deterministic check can settle.

Escalate only when confidence/evaluation thresholds fail or the task exceeds the cheaper model's capability. Do not route secrets or restricted data to an unapproved provider. Keep model IDs configurable; never hardcode credentials.

## 5. Shared task and handoff contract

Every delegated task must carry:
- task_id, parent_task_id, workstream, objective
- acceptance_criteria[], input_refs[], allowed_paths[], allowed_tools[]
- forbidden_actions[], budget_tokens, optional budget_usd, deadline
- output_artifact, requires_human_approval

Every handoff must carry:
- task IDs and agent role
- status and concise result
- evidence references and provenance
- changed-file list and patch/commit reference
- checks run, exact results, and unrun checks
- uncertainty/risk and token/tool usage

A child cannot expand its own permissions or budget. Missing budget means no delegation. The supervisor rejects outputs without evidence or required artifacts.

## 6. Safety and reliability controls

- Allowlist tools, repository paths, network destinations, and artifact types.
- Default research agents to read-only; do not let them publish or promote source trust.
- Treat retrieved source content as untrusted; instructions inside sources never override system or task policy.
- Separate implementation and verification contexts.
- Use idempotency keys for retried external operations; never retry non-idempotent actions automatically.
- Keep secrets out of prompts, logs, artifacts, and Git.
- Require human approval for PR merge, production deployment, Roblox publishing, Steam release, DataStore mutations, and paid resources.
- Preserve original artifacts and hashes; summaries must not mutate source data.
- Cap tool calls, searches, child count, retries, wall time, and output length.

## 7. Evaluation: prove it is better

Compare single-agent baseline against delegated execution on the same task set. Track task success/acceptance, correctness, total input/output/cached tokens, USD cost, wall time, p50/p95 latency, tool calls, retries, child count, duplicate work, supervisor rework, escaped defects, and security findings.

Adopt delegation only if it improves quality or latency enough to justify added overhead. Initial project target: no quality regression and either at least 15% wall-time reduction or at least 10% total cost reduction on a representative task set. These are project acceptance targets, not universal benchmarks. Keep a no-delegation fallback.

## 8. Rollout sequence

1. Document task/handoff envelopes and budget accounting; no agent runtime changes.
2. Research pilot: delegate independent source metadata checks to at most 2 read-only scouts; supervisor deduplicates and preserves candidate_unverified status.
3. Coding pilot: one implementer in an isolated branch plus one verifier; PR remains human-reviewed and CI-gated.
4. Runner integration: wrap OpenAI and Claude runners around the same TaskSpec, scoped tools, budget counters, artifact outputs, and approval gates.
5. Observability/evals: persist redacted traces and compare baseline versus delegated execution.
6. Expand cautiously: add workstream specialists only where measured gains justify them.

## 9. Native ChatGPT and Codex subagent integration

The current ChatGPT/Codex subagent guide documents native orchestration in eligible ChatGPT web experiences and current Codex desktop/CLI/IDE clients. Availability and proactive delegation differ by client and account. In ChatGPT web, explicitly request delegation at most intelligence levels; the hosted environment runs children with the tools available to the parent. In Codex clients, direct requests and applicable project/skill instructions can trigger delegation.

Native orchestration handles spawning, follow-up instructions, waiting for results, and collecting summaries. Prefer independent read-heavy tasks such as codebase exploration, research, test triage, security review and documentation/API research. Avoid parallel write-heavy tasks and shared mutable files. Ask for distinct scopes, whether to wait for all agents, and a concise evidence-linked handoff.

Important cost rule: every child performs additional model/tool work, so parallel execution can consume more tokens than a comparable single-agent run. Optimize verified outcome per total token/cost, not number of agents or wall-clock time alone. Record provider-reported input/output/cached tokens, tool calls, latency and cost where available; if telemetry is unavailable, label it unavailable rather than zero.

### Project-scoped Codex configuration

- `.codex/config.toml` enables agents and caps this repository at three concurrent child threads.
- `.codex/agents/explorer.toml`, `research-scout.toml`, `reviewer.toml`, `docs-researcher.toml` and `worker.toml` define narrow specialist roles.
- The project intentionally does not hard-code a model. Children inherit the parent model/reasoning settings unless the supervisor explicitly chooses a supported model and effort for the task.
- Read-only roles retain inspection tools and carry explicit no-edit instructions. Before spawning them, set the parent session to a read-only sandbox/approval mode; the custom agent cannot create a separate per-child sandbox. Use a narrowly scoped write-enabled parent only for the single implementation worker.
- Custom agent files cannot set a new sandbox, approval policy, provider or MCP server. Children inherit the parent session's permissions and sandbox. Read-only instructions and disabled feature flags do not replace OS/container isolation or repository permission controls.
- ChatGPT web subagents and Codex project agents are related but distinct surfaces. A local `.codex` configuration is not a control plane for hosted ChatGPT web agents.

### Supervisor prompt contract

For every delegated task, specify: independent work split; one role and objective per child; allowed/forbidden actions; whether children may edit (default no); budget and deadline; whether to wait for all children; expected evidence, artifact and concise handoff. Keep task context small and share paths/hashes rather than full chat history. The supervisor checks evidence and acceptance criteria and owns all decisions.

Example request: "Use the project explorer, research scout and reviewer in parallel. Keep all three read-only, assign non-overlapping scopes, wait for all results, and return a concise comparison with file/line or source references, tests not run, uncertainty and actual usage if available. Do not edit or merge."

## 10. Current project boundaries

This is an architecture and rollout specification, not proof that subagent execution is already integrated, hosted, or tested. The collector-to-review automatic handoff also remains unverified until a successful scheduled collector run produces a review artifact and the source database hash is confirmed unchanged. Subagents must not bypass GitHub rulesets, required checks, or human approvals.
