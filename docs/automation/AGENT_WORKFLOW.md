# Cost-Efficient Multi-Agent Workflow

Use parallel agents only when work can be separated by files and acceptance criteria. The goal is lower wall-clock time and less repeated context, not more agents for their own sake.

## Roles

| Role | Responsibility | Preferred work shape |
|---|---|---|
| Architect | Defines interfaces, constraints, risks and acceptance criteria | Short, high-reasoning planning task |
| Researcher | Finds primary sources and extracts claims with links, dates and caveats | Parallel bounded research; no unsupported numeric claims |
| Implementer | Changes one isolated module or document | Small patch in its own branch/worktree |
| Test engineer | Writes failing tests and checks edge cases | Independent test plan and executable tests |
| Reviewer | Reviews diff against requirements and security rules | Fresh context; should not simply repeat implementer's reasoning |
| Integrator | Resolves interfaces, runs full suite and prepares release notes | Sequential final integration |

## Parallelization rules
1. Architect writes a task contract: files owned, interfaces, non-goals, tests and expected output.
2. Split work by non-overlapping files or directories. Do not let agents edit the same file concurrently.
3. Each implementer uses an isolated branch/worktree and commits a small patch.
4. Test engineer writes tests against the contract; do not let the implementer define all acceptance criteria alone.
5. Reviewer receives the requirements and diff, not only the implementer's summary.
6. Integrator merges only after tests, lint, type checks and build pass.

## Context and token budget
- Send agents only relevant source files, interfaces, failing tests and task contract.
- Keep long logs, benchmark output and research excerpts in files; pass a short index and exact paths.
- Use cheaper/smaller models for bounded classification, extraction, formatting, repetitive test scaffolding and log triage after quality is measured.
- Reserve stronger reasoning models for architecture, ambiguous bugs, security, performance trade-offs and final review.
- Cache stable instructions and tool schemas; keep tool ordering and output formats deterministic where supported.
- Stop parallel work when coordination/review overhead exceeds expected benefit.

## Quality gates
- Every code change has a test or explicit reason why it cannot be tested automatically.
- Research claims include source URL, retrieval date, methodology and evidence class.
- Asset provenance and license are recorded before shipping.
- No agent may publish a Roblox experience, upload a Steam build, spend money, expose credentials or perform destructive actions without explicit approval.

## Current limitation
This repository defines an agent-ready process; it does not itself provision external agent accounts or run background agents. Use connected tools or configured local agents when available, and report which ones actually ran.


## Adopted workflow gates (2 January 2027)

For non-trivial work, use the lifecycle **spec → plan → incremental build → test → independent review → PR**. The full adoption register and tool-specific boundaries are in [Agent and inference toolkit adoption](../references/AGENT_TOOLKIT_ADOPTION.md).

- Spec significant changes; state assumptions, acceptance criteria, boundaries, tests and deferred scope.
- Plan small tasks with explicit file ownership, dependencies, commands and rollback.
- Search existing code before adding a dependency or abstraction.
- Use red/green/refactor for behavior changes where practical; preserve tests and safety checks during simplification.
- Review callers, data flow, security, error paths and load—not only changed lines.
- Fresh reviewers provide severity, reproduction, fix and impact; they do not merge.
- For task-to-PR automation, use an isolated branch/worktree and bounded review rounds; stop and ask rather than silently merge.
- Keep all provider routing optional until benchmarked. Do not replace the direct OpenAI runner with OmniRoute until the gateway passes security, quality, latency, cost and failure-mode gates.
- Graphify output is generated context, not canonical truth; distinguish extracted, inferred and ambiguous edges and exclude secrets/private data.
