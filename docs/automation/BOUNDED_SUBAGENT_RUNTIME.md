# Bounded Delegation Runtime Contract

**Status:** Shared contracts and deterministic budget enforcement implemented; provider-specific child execution is not yet connected.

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
