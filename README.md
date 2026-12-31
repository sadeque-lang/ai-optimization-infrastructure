# AI Optimization Infrastructure

**Version:** 3.2.0

A modular workspace for evidence-aware AI optimization, research collection, and automated game-development workflows.

## Repository contents
- [Master playbook](MASTER_PLAYBOOK.md): six-layer AI architecture, Roblox and Steam co-op/friendslop strategy.
- [Game development workflows](docs/GAME_DEVELOPMENT_WORKFLOWS.md): production and QA workflows.
- [Playtest metrics](docs/PLAYTEST_METRICS.md): minimal telemetry schema, metrics and feedback loop.
- [Release checklist](docs/GAME_RELEASE_CHECKLIST.md): gated Roblox and Steam release checks.
- [Engine automation comparison](docs/ENGINE_AUTOMATION_COMPARISON.md): Roblox vs Godot vs Unity trade-offs.
- [Collector adapter status](docs/ADAPTER_STATUS.md): implemented and planned research adapters.
- [Research register](docs/RESEARCH_REGISTER.md): official platform docs separated from secondary market data.
- [Roblox starter template](templates/roblox/README.md): pinned Rojo/Wally/Lune scaffold.
- [Agent instructions](AGENTS.md): safe, reviewable repository operating rules.
- [Multi-agent workflow](docs/AGENT_WORKFLOW.md): cost-aware role splitting and isolated implementation/review.
- [Benchmark suite](benchmarks/README.md): repeatable model and agent evaluations with Python, Roblox and Steam task contracts.
- [Claude overnight runner](docs/OVERNIGHT_RUNNER.md): bounded Claude CLI task queue, setup, limits and safety.
- [OpenAI overnight runner](docs/OPENAI_OVERNIGHT_RUNNER.md): bounded Responses API tool bridge and manual GitHub Actions workflow.
- [Hugging Face integration](docs/HUGGING_FACE_INTEGRATION.md): private evaluation registry and model discovery.
- [Source verification ledger](data/source_verification_ledger.csv): 39 inherited source claims with first-pass row-level statuses; see the audit report for partial, pending and unsupported claims.

## Quick start (Python collector)
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
aiopt-collect --config config.json --dry-run
```

The collector supports RSS/Atom, arXiv public API and GitHub repository search, with SQLite deduplication, atomic CSV export and Markdown digests. GitHub authentication is optional via GITHUB_TOKEN. YouTube and Instagram adapters are explicitly disabled/not implemented. Evidence tiers are heuristic discovery triage, not independent verification.

A one-off artifact-only hosted collection succeeded (run 52877449348): 236 candidates discovered and 140 inserted. CSV, SQLite and the nightly digest were uploaded as a review artifact. The recurring 20:00 UTC schedule remains configured; this one-off run does not prove the scheduled trigger.

## Game development
- Roblox: Studio MCP + partially managed Rojo/Git workflow. See the starter template and game workflow docs.
- Steam co-op: prototype the social loop before committing to a full production scope. Compare Godot and Unity using the engine automation spike.
- Steam lobbies provide grouping and invites; choose a separate gameplay transport where online multiplayer is required.

## Security and release policy
Never commit API keys, Roblox cookies, Steamworks credentials or signing keys. Production publishing, SteamPipe uploads, account permission changes, destructive operations and paid cloud spend require explicit approval. CI does not publish games.


## Workstream branches
See [branch strategy](docs/BRANCH_STRATEGY.md) and [repository audit](docs/REPOSITORY_AUDIT.md). Workflows, data, Computer Vision, Roblox, Steam and master governance have separate branches. `main` remains the integration branch.
