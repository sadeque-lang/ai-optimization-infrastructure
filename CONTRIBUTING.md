# Contributing

Thanks for improving AI Optimization Infrastructure. Keep changes small, evidence-backed and easy to review.

## Before changing code
1. Read AGENTS.md, the master playbook and the relevant workstream guide.
2. Check open pull requests and current main before duplicating work.
3. Create a focused branch from current main. Do not push directly to main.
4. Keep generated collector outputs and private datasets out of Git; use workflow artifacts.

## Local setup
Requires Python 3.10+.

    python -m venv .venv
    python -m pip install -e .
    python -m unittest discover -s tests -v
    python -m compileall -q src run_collector.py tools
    node --check website/app.js

GitHub Actions also validates JSON configuration, portal data and internal links.

## Pull request checklist
- Describe the problem, scope and user-visible effect.
- Link relevant issue, source, run, artifact or commit evidence.
- Add or update tests for behavior changes; include exact commands and outcomes.
- Update canonical docs and the portal when status or user workflows change.
- Keep secrets, tokens, cookies, personal data and private assets out of the diff.
- Preserve human approval for merges, production deploys, paid resources, publishing and destructive actions.
- State what was not tested and any known limitations.

## Research contributions
- Deduplicate by canonical URL and content hash.
- Record publisher, date checked, source class, evidence, limitations and license.
- Treat discovery scores as triage only; do not silently promote a candidate to verified.
- Distinguish vendor claims from independently reproduced results.

## Automation and agent contributions
- Start deterministic; delegate only independent subtasks.
- Enforce task identity, allowed tools/paths, token budgets, timeouts and retry ceilings.
- Research and verification agents are read-only.
- Keep implementation and independent verification separate.
- Do not claim provider-backed subagent execution until isolated runs, traces, artifacts and actual usage telemetry are verified.

## Release
PRs must pass required CI. Production deployment occurs from main through the Vercel workflow. Verify the deployment SHA, READY state, stable alias and relevant user journeys after release.
