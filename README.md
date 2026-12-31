# AI Optimization Infrastructure

**Version:** 3.2.0

A modular workspace for evidence-aware AI optimization, research collection, Computer Vision experimentation, and automated game-development workflows.

## Start here

- [Complete platform reference](docs/PLATFORM_REFERENCE.md) — architecture, all workstreams, implementation boundaries, data paths and governance.
- [Operations runbook](docs/OPERATIONS_RUNBOOK.md) — local/hosted execution, safe operating steps, troubleshooting and rollback.
- [Data catalog](docs/DATA_CATALOG.md) — collector schemas, verification ledger, benchmark records and artifact handling.
- [Master playbook](MASTER_PLAYBOOK.md) — six-layer AI architecture and game-development strategy.
- [Repository audit](docs/REPOSITORY_AUDIT.md) — current risks, completed controls and remaining work.

## Workflows and research

- [Research collector adapter status](docs/ADAPTER_STATUS.md) — implemented RSS/Atom, arXiv and GitHub adapters; disabled/not-implemented adapters.
- [Research register](docs/RESEARCH_REGISTER.md) and [source verification ledger](data/source_verification_ledger.csv) — sources and claim-level caveats.
- [Computer Vision workflow](docs/COMPUTER_VISION_WORKFLOW.md) — task roster, candidate stack and evaluation contract.
- [OpenAI bounded runner](docs/OPENAI_OVERNIGHT_RUNNER.md) — manual-only hosted runner and safety limits.
- [Claude CLI overnight runner](docs/OVERNIGHT_RUNNER.md) — local task queue and budget limits.
- [Hugging Face integration](docs/HUGGING_FACE_INTEGRATION.md) — private evaluation registry and compute caveats.
- [Agent workflow](docs/AGENT_WORKFLOW.md) — cost-aware role splitting and independent verification.
- [Branch strategy](docs/BRANCH_STRATEGY.md) — workstream isolation and PR flow.

## Game-development workstreams

- [Game development workflows](docs/GAME_DEVELOPMENT_WORKFLOWS.md) — Roblox and Steam/co-op production guidance.
- [Roblox audit](docs/ROBLOX_AUDIT.md) and [Roblox starter template](templates/roblox/README.md).
- [Steam audit](docs/STEAM_AUDIT.md).
- [Playtest metrics](docs/PLAYTEST_METRICS.md) and [game release checklist](docs/GAME_RELEASE_CHECKLIST.md).
- [Engine automation comparison](docs/ENGINE_AUTOMATION_COMPARISON.md).

## Quick start — Python collector

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
aiopt-collect --config config.json --dry-run --verbose
```

The collector supports RSS/Atom, arXiv public API and GitHub repository search, with SQLite deduplication, atomic CSV export and Markdown digests. GitHub authentication is optional via `GITHUB_TOKEN`. YouTube and Instagram are explicitly disabled/not implemented. Evidence tiers are heuristic discovery triage, not independent verification.

The hosted collector is scheduled for 20:00 UTC (02:00 Asia/Dhaka) and uploads collection snapshots as review artifacts. A successful one-off run does not prove that the scheduled trigger has fired. See the [runbook](docs/OPERATIONS_RUNBOOK.md) for verification.

## Current implementation boundaries

- OpenAI runner: manual-only; one-off API/tool-call smoke passed, but a full coding task through the official workflow remains pending.
- Hugging Face: registry/discovery documentation exists; no persistent VM or paid job is running.
- Computer Vision: research coverage and evaluation requirements exist; no benchmark baseline is claimed.
- Roblox: template build CI exists; it does not publish or validate a live game.
- Steam: platform/playtest/networking guidance exists; no live Steamworks/SteamPipe integration is configured.
- Generated research and runner outputs are artifacts, not auto-committed changes.

## Security and release policy

Never commit API keys, Roblox cookies, Steamworks credentials or signing keys. Use repository Actions secrets for hosted credentials. Production publishing, SteamPipe uploads, account permission changes, destructive operations, branch-protection changes and paid cloud spend require explicit approval. CI does not publish games.

See [AGENTS.md](AGENTS.md) for repository operating rules.
