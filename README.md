# AI Optimization Infrastructure

A modular workspace for evidence-aware AI optimization, research collection, and automated game-development workflows.

## Repository status
- Initialized on 2026-12-31.
- Master playbook: [MASTER_PLAYBOOK.md](MASTER_PLAYBOOK.md)
- Roblox and Steam co-op workflow: [docs/GAME_DEVELOPMENT_WORKFLOWS.md](docs/GAME_DEVELOPMENT_WORKFLOWS.md)
- Research register: [docs/RESEARCH_REGISTER.md](docs/RESEARCH_REGISTER.md)
- Agent operating rules: [AGENTS.md](AGENTS.md)
- CI: repository quality workflow runs Python compile/tests and validates config JSON.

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

The collector currently supports RSS/Atom discovery and SQLite/CSV persistence. Additional source adapters are added only when their access method, terms and reliability are understood. Evidence scores are lexical triage heuristics, not proof or verification.

## Game development focus
- Roblox: Rojo/Rokit/Wally/Lune toolchain, Luau quality gates, secure server-authoritative architecture and CI-built place artifacts.
- Steam co-op: prototype-first workflow, multiplayer/reconnect validation, Steamworks lobbies/invites, Playtest and Remote Play Together where appropriate.
- AI agents may prepare scoped patches and test drafts; all changes pass CI and human review.

## Security and release policy
Never commit API keys, Roblox cookies, Steamworks credentials or signing keys. Production publishing, SteamPipe uploads, account permission changes, destructive operations and paid cloud spend require explicit approval. CI builds artifacts but does not publish games.

## Known limitations
The current collector is an RSS/Atom foundation, not the full original collector v2. YouTube, Instagram, arXiv and GitHub discovery adapters are not included in this initial repository implementation. The original bundle's 39-source catalogue requires independent source-by-source verification before being described as verified.
