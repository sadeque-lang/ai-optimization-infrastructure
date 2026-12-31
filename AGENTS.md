# Repository Agent Instructions

## Read first
- Read the master playbook at docs/architecture/MASTER_PLAYBOOK.md and the relevant workstream guide before changing architecture or behavior.
- Use canonical documentation under docs/domain/. Root-level moved-document files are compatibility pointers; do not edit them as the source of truth.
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
