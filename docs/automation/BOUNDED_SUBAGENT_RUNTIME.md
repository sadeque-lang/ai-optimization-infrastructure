# Bounded Delegation Runtime Contract

**Status:** Shared contracts and deterministic budget enforcement implemented; provider-specific child execution is not yet connected.

## Native ChatGPT and Codex agents

For eligible ChatGPT web sessions, request subagent delegation explicitly when independent parallel work is useful. ChatGPT web runs children in its hosted environment using tools available to the parent; this project-local configuration does not control that hosted environment.

For Codex desktop/CLI/IDE clients, the repository includes:
- `.codex/config.toml`: agents enabled, three concurrent threads maximum, interruption messages retained.
- `.codex/agents/explorer.toml`: read-only repository mapping.
- `.codex/agents/research-scout.toml`: read-only source discovery and provenance.
- `.codex/agents/reviewer.toml`: independent read-only correctness/security review.
- `.codex/agents/docs-researcher.toml`: read-only primary-documentation verification.
- `.codex/agents/worker.toml`: one scoped implementation task.

No model is hard-coded; child agents inherit the parent model and reasoning settings unless the supervisor explicitly selects a supported configuration. Read-only role instructions are not a security boundary. Keep inspection tools available, but set the parent session to read-only sandbox/approval mode before spawning explorer, scout, reviewer or docs researcher. For the implementation worker, use a separate parent session with only the required scoped write permissions. All agents inherit parent sandbox, approval, provider and MCP settings; custom agent files cannot create a separate sandbox or elevate/replace permissions.

Native subagents add model/tool work and may increase total token use. Parallelize only independent tasks, ask the supervisor to wait for and reconcile all requested handoffs, and compare total usage and quality with a single-agent baseline.

## Components

- `AgentRole`: registered specialist roles (research scout, implementer, verifier, security reviewer, documentation).
- `ChildTask`: parent identity, role, task contract, token budget, input references, forbidden actions, output artifact and retry count.
- `DelegationPlan`: validates unique child IDs, parent linkage, a maximum of three children and the supervisor's explicit token allocation.
- `AgentHandoff`: checks identity, role, evidence, artifact, output length and read-only role constraints.
- `UsageLedger`: accumulates input/output/cached tokens and tool calls; rejects negative values and child/supervisor budget overruns.

## Safety defaults

- Research scouts and verifiers must have empty write scopes.
- Child attempts are capped at two total (one retry).
- Children cannot claim another parent or reuse the parent task ID.
- Completed handoffs require evidence references and an output artifact.
- USD budgets are validated separately; they are never inferred from token counts.
- Provider adapters must enforce tool/path isolation and supply actual provider telemetry. The ledger cannot infer usage that a provider does not report.

## Example

```python
from aiopt.automation import AgentRole, ChildTask, DelegationPlan, TaskSpec

parent = TaskSpec(
    task_id="research-001",
    topic="ai_research",
    objective="Collect independent source metadata",
    acceptance_criteria=("Every candidate has a canonical URL",),
    budget_limit_usd=1.00,
)
scout = ChildTask(
    task=TaskSpec(
        task_id="research-001-scout-a",
        topic="ai_research",
        objective="Inspect official documentation metadata",
        acceptance_criteria=("Record publisher and update date",),
        allowed_tools=("read_public_source",),
        budget_limit_usd=0.25,
        max_attempts=2,
    ),
    parent_task_id=parent.task_id,
    role=AgentRole.RESEARCH_SCOUT,
    budget_tokens=4000,
    input_refs=("docs/research/RESEARCH_REGISTER.md",),
    forbidden_actions=("write_repository", "promote_source_trust", "publish"),
    output_artifact="artifacts/research/scout-a.json",
)
plan = DelegationPlan.create(parent, [scout], supervisor_budget_tokens=8000)
```

## Verification and rollout

Run the full standard-library test suite. The first provider pilot must be read-only research scouting; keep all findings at `candidate_unverified` until the normal evidence review is complete. Add an execution adapter only when it can prove isolated context, allowlisted tools, bounded retries, token accounting, artifact persistence and a deterministic no-delegation fallback.

Do not describe this contract as a live multi-agent service until a provider-backed run, trace, artifact and independent verification are available.
