# Repository Agent Instructions

## Read first
- Read the master playbook at docs/architecture/MASTER_PLAYBOOK.md and the relevant workstream guide before changing architecture or behavior.
- Use canonical documentation under docs/ by workstream. Root-level and legacy moved-document files are compatibility pointers; do not edit them as the source of truth.\n- For Blood-language work, read docs/architecture/BLOOD_LANGUAGE_INTEGRATION.md and the exact upstream release's AGENTS.md and skills/blood/SKILL.md; do not treat pre-alpha ownership checking as a complete security boundary.
- Check current issues, pull requests and CI before duplicating work.

## Engineering workflow
- Prefer deterministic workflows and small, reviewable patches.
- Add or update tests for behavior changes; run tests before opening a PR.
- Keep changes in a focused branch; never push directly to main.
- Generated research data is artifact-first. Do not push nightly generated data directly to main.
- A queued, cancelled or skipped workflow is not a passing check.
- Update canonical docs, README and public portal when user-facing behavior or project status changes.

## Research and evidence
- Never claim benchmarks, market statistics, sources or deployments are verified unless reproduced or checked against primary sources.
- Treat inherited source catalogues as research leads, not verified truth.
- Preserve claim-level provenance; collector heuristic tiers are discovery filters only.
- Record uncertainty and unrun checks; do not compress away test failures or source limitations.

## Agent and tool safety
- Use native ChatGPT/Codex subagents when the current client supports them and the task has genuinely independent read-heavy work (exploration, source verification, test triage, documentation research). Ask explicitly for delegation where required; do not assume automatic spawning.
- Keep the supervisor responsible for task decomposition, shared state, budget allocation, conflict resolution and final acceptance. Wait for requested children and consolidate concise evidence-linked handoffs, not raw transcripts.
- Project Codex defaults live in `.codex/config.toml`; role definitions live in `.codex/agents/*.toml`. These customize instructions and supported capabilities, but children inherit the parent session's permissions, provider, MCP servers, sandbox and approval mode. Instructions saying read-only are not a security boundary.
- Prefer read-only parallel work. Use one implementer for a given file set and a separate read-only verifier; never allow concurrent edits to the same files.
- Native subagents perform additional model/tool work and can consume more tokens than a single-agent run. Delegate only when expected quality or latency gains justify overhead; record actual provider-reported usage and never claim savings from agent count alone.
- Keep the repository cap at three concurrent children, no recursive child spawning, and at most one retry per child. These are conservative project policy, not ChatGPT platform limits.
- Prefer one agent. Delegate only independent tasks with explicit acceptance criteria, allowed paths/tools, forbidden actions, budgets, deadlines and required artifacts.
- Maximum three concurrent child tasks; no recursive spawning; at most one retry per child.
- Research scouts and verifiers are read-only. Keep implementers isolated and verification independent.
- Never let a child expand its permissions or budget.
- Never commit API keys, Roblox cookies, Steamworks tokens, signing keys or personal data.
- Do not publish games, submit store builds, spend money, change account permissions or perform destructive actions without explicit approval.
- Preserve user data; avoid force pushes and destructive history rewrites.

## Release
- Human approval is required for merge, production deployment, game publishing, paid compute and destructive actions.
- Verify exact commit SHA, CI result, deployment state and relevant runtime behavior before claiming success.


## Selective agent-toolkit practices

Follow the canonical [toolkit adoption register](docs/references/AGENT_TOOLKIT_ADOPTION.md). For substantial work: specify measurable acceptance criteria, plan atomic tasks, implement incrementally, test behavior, and perform an independent whole-path review before opening a PR. Reuse existing abstractions and avoid unnecessary dependencies. Simplification must not remove validation, security, error handling, accessibility or tests.

Use one supervisor and at most three independent child tasks. No recursive spawning, no overlapping writers, one retry maximum, explicit per-task budgets and compact evidence handoffs. Do not claim token savings without provider usage telemetry and a comparable baseline.

OmniRoute is not the default runner: use only as a local, optional evaluation until its pinned release passes security and same-task quality/cost/latency/reliability tests. Ponytail and Agent Skills contribute selected workflow practices, not permission overrides. Graphify is a generated local index; extracted/inferred/ambiguous edges must remain labelled and never replace source docs. Exclude secrets, credentials, private datasets and user media from graph ingestion.
