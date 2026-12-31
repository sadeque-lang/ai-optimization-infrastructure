# AI Optimization Infrastructure

**Version:** 3.2.0 · **Documentation snapshot:** 31 December 2026

A modular workspace for evidence-aware AI optimization, research collection, bounded AI-assisted automation, Computer Vision evaluation, and game-development workflows.

## Repository map

| Folder | Purpose |
|---|---|
| `.github/` | GitHub Actions, issue templates and PR templates (reserved paths) |
| `src/aiopt/` | Python package and collector implementation |
| `tools/` | Bounded runner implementations and queue examples |
| `config.json` | Current collector configuration |
| `data/research/` | Source verification ledger and research data |
| `evaluation/benchmarks/` | Benchmark task definitions and result templates |
| `tests/` | Automated regression tests |
| `templates/roblox/` | Roblox/Rojo starter project |
| `docs/architecture/` | Platform blueprint, master playbook, audit and branch strategy |
| `docs/operations/` | Deployment plans, runbooks and execution records |
| `docs/research/` | Research register, source audit, adapter status and data catalog |
| `docs/automation/` | Agent, OpenAI, Claude and Hugging Face workflow guides |
| `docs/computer-vision/` | Computer Vision task and evaluation workflow |
| `docs/game-development/` | Roblox, Steam, co-op, playtesting and release guidance |
| `docs/references/` | Curated primary-source library and provenance policy |\n| `docs/site/` | Public portal information architecture and query behavior |
| `docs/workstreams/` | Workstream branch map and ownership notes |
| `website/` | Static public field guide deployed on Vercel |

Start with the [AI Optimization Master Bundle](docs/architecture/AI_OPTIMIZATION_MASTER_BUNDLE.md), review the [bounded subagent and token-efficiency policy](docs/architecture/BOUNDED_SUBAGENTS_AND_TOKEN_EFFICIENCY.md), browse the [documentation index](docs/README.md), or visit the [Workflow engineering portal](https://ai-optimization-field-guide.vercel.app). The portal includes a local curated Q&A/search interface, six-layer architecture, automation workflows, deployment and rollback plans, research resources, development logs and a searchable documentation library. Its answers are static reviewed content, not a live LLM service.\n\nSee the consolidated [deployment master plan](docs/operations/DEPLOYMENT_MASTER_PLAN.md), [new resource catalog](docs/research/RESOURCE_CATALOG_2026-12-31.md), and [portal information architecture](docs/site/PORTAL_INFORMATION_ARCHITECTURE.md).

## Project history and audit

- [Complete project history, audit findings, failures, and next steps](docs/operations/PROJECT_HISTORY_AND_AUDIT.md).

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
python -m pip install -e .
python -m unittest discover -s tests -v
aiopt-collect --config config.json --dry-run --verbose
```

The collector supports RSS/Atom, the public arXiv API and GitHub repository search. YouTube, Instagram, Steam sales/partner data and Roblox analytics adapters are not represented as implemented. Discovery scores are heuristic triage, not verification.

## Implementation boundaries

- **Collector:** hosted one-off collection succeeded; confirm a scheduled event before claiming recurring operation.
- **OpenAI runner:** API/tool-call smoke passed; full coding task through the official workflow remains pending.
- **Claude runner:** local queue runner, not a persistent hosted worker.
- **Hugging Face:** no persistent VM or paid Job is running.
- **Computer Vision:** research and evaluation contract documented; no benchmark baseline claimed.
- **Roblox:** template build CI exists; no live game publish or runtime integration claimed.
- **Steam:** documentation exists; no live Steamworks/SteamPipe integration claimed.

## Evidence policy

Primary vendor/maintainer documentation is authoritative for documented product behavior, not independent proof that our code works. Each claim needs an exact source, retrieval date, methodology and scope. See [trusted source register](docs/references/TRUSTED_SOURCES.md) and [source verification ledger](data/research/source_verification_ledger.csv).

## Security

Never commit API keys, Roblox cookies, Steamworks credentials, signing keys, private footage or private datasets. Paid compute, production publishing, account permission changes, destructive operations and governance changes require explicit approval. See [AGENTS.md](AGENTS.md) and [operations runbook](docs/operations/OPERATIONS_RUNBOOK.md).
