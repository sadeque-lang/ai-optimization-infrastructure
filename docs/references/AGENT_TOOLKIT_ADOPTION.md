# Agent and inference toolkit adoption

**Reviewed:** 2 January 2027  
**Status:** selected skills are installed project-locally; OmniRoute and Graphify CLIs are pinned in setup scripts and being verified by cross-platform CI. Provider routing and graph generation remain disabled.  
**Scope:** AI Optimization Infrastructure, its research/coding workflows, and the public field guide.

This record adds four upstream projects as references and selective practices. Eight selected skills are vendored under `.agents/skills/`. CLI installation is automated by `scripts/install-agent-toolkit.ps1` and `.sh`; CI verifies the packages on Ubuntu and Windows. No provider credentials are configured and no server/graph is running.

## Decisions at a glance

| Upstream | Adopt | Do not assume |
|---|---|---|
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Candidate OpenAI-compatible gateway for optional model routing, quota-aware fallback, caching and cost/usage visibility. | Provider availability, free quotas, privacy, quality or savings are not guaranteed. Do not replace the current OpenAI runner before a controlled benchmark and security review. |
| [Ponytail](https://github.com/dietrichgebert/ponytail) | Minimal-change discipline; inspect existing abstractions; whole-path review; test risky logic; rank repo debt; isolated task branches and fresh review rounds. | Its published token/time/cost/security benchmark numbers are maintainer-reported for its own test setup, not results for this repository. |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Selective lifecycle practices: spec, task breakdown, incremental implementation, TDD, context engineering, source-driven decisions and independent doubt/review. | Do not bulk-install all skills or duplicate existing Codex/AGENTS rules. Host compatibility and skill invocation vary. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Pilot a local, incrementally updated code/document knowledge graph with explicit provenance and edge labels. | Its token-reduction figures are project-specific; multimodal/document extraction may call a model and consume tokens. A graph is an index, not verified truth. |

## Operating workflow — now the default for non-trivial changes

1. **Triage:** read `AGENTS.md`, current issue/PR state, canonical docs and affected code. Reuse existing functionality before adding dependencies or new abstractions.
2. **Specify:** for a new feature, architecture change, multi-module change or work expected to exceed 30 minutes, record objective, user-visible behavior, constraints, commands, acceptance criteria, tests, boundaries, out-of-scope items and open questions. For bundled independent capabilities, first create a small capability/dependency map.
3. **Plan:** write ordered, atomic tasks with file ownership, dependencies, verification commands, risks and rollback. Identify parallel work only where files/interfaces do not overlap.
4. **Implement incrementally:** one thin vertical slice at a time; test-first for behavior changes; reuse existing code and dependencies; avoid speculative frameworks and abstractions.
5. **Verify independently:** run targeted tests, full relevant CI, security/dependency checks and a fresh-context whole-path review. Review code outside the diff when changed behavior crosses existing call paths.
6. **Record and ship:** update canonical docs/history with exact commit, workflow run, artifacts and known gaps. Open a PR; never auto-merge or publish production without explicit approval.

### Parallel work contract

- One supervisor owns task scope, budget, shared state and final acceptance.
- Default to one implementer plus one read-only verifier. Add independent research scouts only when expected value exceeds coordination cost.
- Maximum three concurrent child tasks; no recursive spawning; at most one retry per child.
- Each task must state objective, acceptance criteria, owned paths, allowed tools, forbidden actions, token/cost ceiling, deadline and required evidence.
- Never assign concurrent writers to the same file. Research and verification remain read-only.
- Handoffs include status, concise conclusion, evidence/paths, exact tests, uncertainty, changed files and actual usage telemetry when available.
- Do not claim subagent savings without provider-reported usage and comparable single-agent baselines.

### Simplification and review rules (Ponytail-inspired)

- Search for existing components, utilities, types and dependencies before writing new code.
- Prefer the smallest complete change, not the fewest lines. Never remove validation, authorization, error handling, accessibility, observability or tests to reduce tokens.
- Review changed code plus callers, data flow, persistence, concurrency, failure paths and load assumptions.
- Every high-risk logic path needs a meaningful regression test.
- Report findings with severity, affected path, failure scenario, concrete fix and consequence of leaving it.
- Keep deliberate shortcuts visible in a debt ledger with owner/trigger for revisiting; no silent TODO accumulation.
- Use separate task branches/worktrees and fresh review context for substantial PRs. Review rounds stop at a bounded limit and escalate unresolved findings; no agent merges.

## Tool-specific evaluation plans

### OmniRoute — optional inference gateway

**Potential fit:** a single OpenAI-compatible endpoint could make it easier to compare providers, fallback routes and quotas without rewriting runner clients. The upstream advertises provider/model aggregation, routing strategies, caching, compression, auth and usage telemetry.

**Pilot gates:**
1. Pin a release/tag and inspect its license, install scripts, dependency tree, security policy, auth posture, provider terms and data/logging behavior.
2. Run locally or in an isolated disposable environment with synthetic/non-sensitive prompts only. Bind management interfaces to loopback; use a unique gateway key; never expose the dashboard publicly.
3. Connect one approved provider credential from environment/secret storage; do not use account cookies, browser sessions or providers whose terms disallow the intended use.
4. Benchmark the existing direct OpenAI runner against OmniRoute using the same task set, model capability class, prompt, output limits and concurrency. Record task correctness, tool-call success, TTFT, p50/p95 latency, retries/fallbacks, input/output/cache tokens, cost and failure modes.
5. Test outage, quota exhaustion, malformed responses, timeouts, retry loops, provider data handling and secret redaction.
6. Adopt only if measured outcome quality is non-inferior and the latency/cost/reliability trade-off is better. Keep direct OpenAI as a fallback until the gateway passes acceptance.

**Current status:** pinned CLI install is implemented and CI-tested; not configured, started or connected to the OpenAI runner. The user's local machine still needs the setup script run.

### Ponytail — engineering discipline

Use the principles above immediately in our own workflow. Evaluate the actual plugin/skills separately before installation. Its README describes whole-repository audit/review and task-to-PR with isolated worktrees and fresh review rounds; task-to-PR explicitly does not merge. Its benchmark claims are not imported into our metrics.

**Current status:** two selected Ponytail skills are installed project-locally. Native plugin lifecycle hooks and task-to-PR automation are deliberately not enabled.

### Agent Skills — reusable engineering workflows

Use relevant practices by task type rather than installing the entire pack:
- `spec-driven-development` for substantial or ambiguous features.
- `planning-and-task-breakdown` for multi-step work and parallel tasks.
- `incremental-implementation` and `test-driven-development` for code changes.
- `source-driven-development` for framework/dependency decisions.
- `doubt-driven-development` and `code-review-and-quality` for high-impact review.
- `context-engineering` for compact, provenance-preserving handoffs.

Before any host-specific install, inspect the exact skill and its scripts, confirm the host/version, pin the upstream revision, and record license/provenance. Do not copy instructions that conflict with this repository's protected-branch, human-approval or secret-handling rules.

**Current status:** five selected Agent Skills are installed project-locally under `.agents/skills/`; no full 26-skill bulk install or plugin hooks are enabled.

### Graphify — project knowledge graph

**Pilot scope:** start with repository source, canonical Markdown docs, architecture/ADR files and public reference metadata. Exclude `.env`, secrets, private user data, credentials, local model weights, private footage/datasets, generated binaries and unrelated repositories.

**Pilot steps:**
1. Inspect package/release provenance and supported Python/runtime requirements; pin the version.
2. Run locally on a clean checkout and a small representative corpus first.
3. Compare extracted AST/code edges with manually checked relationships; label extracted, inferred and ambiguous edges separately.
4. Confirm that incremental updates remove stale edges and preserve file/source provenance.
5. Measure build time, graph size, query usefulness, token use and correctness against a fixed set of project questions.
6. Keep graph output as a generated artifact, not canonical documentation; rebuild from source and never let graph output overwrite source files.

**Current status:** Graphify skill is installed project-locally and CLI installation is pinned/CI-tested; no graph generated.

## Evaluation scorecard

No tool is promoted from candidate to adopted integration without this evidence:

| Dimension | Required evidence |
|---|---|
| Correctness | Fixed representative task set; outcome-graded results and regressions |
| Cost | Actual provider usage/cost; include gateway/agent overhead |
| Latency | TTFT and p50/p95 end-to-end time |
| Reliability | Success rate, retries, fallback behavior and recoverability |
| Security | Threat model, permissions, secrets, network exposure, logs and dependency review |
| Reproducibility | Pinned versions, commands, environment, commit and raw result artifacts |
| Maintainability | Upgrade path, owner, rollback and operational burden |

## Upstream references and licensing

- OmniRoute — MIT (as shown by its repository); [repository](https://github.com/cheaper-inference/OmniRoute), [security policy](https://github.com/cheaper-inference/OmniRoute/blob/main/SECURITY.md), [inference auth posture](https://github.com/cheaper-inference/OmniRoute/blob/main/docs/security/INFERENCE_AUTH_POSTURE.md), [guardrails](https://github.com/cheaper-inference/OmniRoute/blob/main/docs/security/GUARDRAILS.md).
- Ponytail — MIT (as shown by its repository); [repository](https://github.com/dietrichgebert/ponytail), [benchmark methodology/results](https://github.com/dietrichgebert/ponytail/blob/main/benchmarks/results/2026-10-07-agentic.md).
- Agent Skills — MIT (as shown by its repository); [repository](https://github.com/addyosmani/agent-skills), [skill catalogue](https://github.com/addyosmani/agent-skills/tree/main/skills).
- Graphify — repository reports Apache-2.0 and MIT license files; verify the license for the exact pinned release and each component before redistribution; [repository](https://github.com/Graphify-Labs/graphify).

Upstream README statistics, free-tier token totals, star counts, benchmark percentages and performance claims are volatile or maintainer-reported. They are leads, not our measured results. Recheck upstream versions and license files before upgrades or redistribution. See [install lock](AGENT_TOOLKIT_INSTALL_LOCK.md) for exact pins and local setup commands.
