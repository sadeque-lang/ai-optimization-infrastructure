# AI Optimization Infrastructure

A modular workspace for evidence-aware AI optimization, research collection, and automated game-development workflows.

## Repository contents
- [Master playbook](MASTER_PLAYBOOK.md): six-layer AI architecture plus Roblox and Steam co-op/friendslop workflows.
- [Game development workflows](docs/GAME_DEVELOPMENT_WORKFLOWS.md): practical automation and QA roadmap.
- [Research register](docs/RESEARCH_REGISTER.md): official platform documentation separated from secondary market analysis.
- [Agent instructions](AGENTS.md): safe, reviewable repository operating rules.
- [Collector](src/aiopt/collector.py): standard-library RSS/Atom discovery foundation with SQLite deduplication and atomic CSV export.
- [Quality workflow](.github/workflows/quality.yml): Python compile/tests and JSON validation.

## Quick start
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
aiopt-collect --config config.json --dry-run
```

## Evidence policy
Collector scores are heuristic discovery triage, not proof or verification. The original source bundle's catalogue requires independent source-by-source validation. The collector currently implements RSS/Atom only; arXiv, GitHub and social platform adapters are not yet in this repository implementation.

## Game development focus
- Roblox: Rojo/Rokit/Wally/Lune, Luau quality gates, secure server-authoritative architecture and CI-built place artifacts.
- Steam co-op: prototype-first workflow, multiplayer/reconnect validation, Steamworks lobbies/invites, Playtest and Remote Play Together where appropriate.
- AI agents may prepare scoped patches and test drafts; all changes pass CI and human review.

## Security
Never commit API keys, Roblox cookies, Steamworks credentials or signing keys. Production publishing, SteamPipe uploads, account permission changes, destructive operations and paid cloud spend require explicit approval. CI does not publish games.
