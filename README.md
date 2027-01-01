# AI Optimization Infrastructure

**Version:** 3.3.0 · **Project snapshot:** 1 January 2027

A modular workspace for evidence-aware AI optimization, research collection, bounded AI-assisted automation, Computer Vision evaluation, and game-development workflows.

## Start here

| If you want to… | Start with |
|---|---|
| Understand the overall system | [AI Optimization Master Bundle](docs/architecture/AI_OPTIMIZATION_MASTER_BUNDLE.md) |
| Evaluate the Blood systems language | [Blood integration assessment](docs/architecture/BLOOD_LANGUAGE_INTEGRATION.md) |
| Run or audit automation | [Operations runbook](docs/operations/OPERATIONS_RUNBOOK.md) |
| Configure and use Codex project subagents | [Codex agent guide](.codex/README.md) and [agent roles](.codex/agents/) |
| Understand shared task and subagent controls | [Bounded delegation runtime](docs/automation/BOUNDED_SUBAGENT_RUNTIME.md) |
| Find a topic-specific guide | [Documentation index](docs/README.md) |
| See the public explanation | [Workflow engineering portal](https://ai-optimization-field-guide.vercel.app) |
| Review the complete history | [Project history and audit](docs/operations/PROJECT_HISTORY_AND_AUDIT.md) |

The public portal contains a local curated Q&A/search interface, six-layer architecture, automation workflows, deployment and rollback plans, research resources, development logs and a searchable documentation library. Its answers are static reviewed content, not a live LLM service.

## Repository map

| Path | Purpose |
|---|---|
| `.codex/` | Project-scoped Codex subagent defaults and specialist role definitions |
| `.github/workflows/` | CI, collector and deployment automation |
| `src/aiopt/` | Python package, shared automation contracts and collector |
| `tools/` | Provider runners and deterministic review utilities |
| `config.json` | Collector configuration |
| `data/research/` | Research data and source-verification ledger |
| `evaluation/benchmarks/` | Canonical benchmark definitions, tasks and result templates |
| `tests/` | Offline regression and safety tests |
| `templates/roblox/` | Roblox/Rojo starter project |
| `docs/architecture/` | Master blueprint, platform architecture and audit |
| `docs/automation/` | Shared automation, agent and runner guides |
| `docs/operations/` | Runbooks, deployment plans and execution records |
| `docs/research/` | Research register, source audits and adapter status |
| `docs/computer-vision/` | Computer Vision evaluation workflow and It's Giving / Virtual Hand Clone integration |
| `docs/game-development/` | Roblox, Steam, co-op and release guidance |
| `docs/references/` | Trusted-source register and provenance policy |
| `docs/site/` | Portal information architecture |
| `docs/workstreams/` | Workstream ownership and branch map |
| `website/` | Static public field guide deployed on Vercel |

## Computer Vision integration\n\nThe `cv/itsgiving-virtual-hand-integration` workstream keeps It's Giving as the primary Windows/OBS app and ports Virtual Hand Clone's full 21-landmark, two-hand tracking semantics into its existing MediaPipe runtime. See [the integration audit and runtime contract](docs/computer-vision/ITSGIVING_VIRTUAL_HAND_INTEGRATION.md). The initial pure-Python classifier and tests are under `workstreams/computer-vision/itsgiving/`. Webcam accuracy and OBS end-to-end behavior remain pending hardware validation.\n\n## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, test commands, evidence requirements and the pull-request checklist. Use the [bug report](https://github.com/sadeque-lang/ai-optimization-infrastructure/issues/new?template=bug-report.yml) or [feature request](https://github.com/sadeque-lang/ai-optimization-infrastructure/issues/new?template=feature-request.yml) templates for scoped proposals.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
python -m pip install -e .
python -m unittest discover -s tests -v
aiopt-collect --config config.json --dry-run --verbose
```

The collector supports RSS/Atom, the public arXiv API and GitHub repository search. YouTube, Instagram, Steam sales/partner data and Roblox analytics adapters are not represented as implemented. Discovery scores are heuristic triage, not verification.

## Current implementation boundaries

- **Collector:** scheduled main-branch collection and automatic review handoff both passed on 31 December 2026; see `docs/research/ADAPTER_STATUS.md` for run IDs and boundaries.
- **Creator video research:** six Aiden Johnston transcript pages have been reviewed at text level and one additional post is metadata-only. Original media has not been watched and the profile is not exhaustively enumerated. Instagram is not scraped; see the [partial analysis](docs/research/AIDEN_JOHNSTON_VIDEO_ANALYSIS_2027-01-01.md) and [creator video pipeline](docs/automation/CREATOR_VIDEO_PIPELINE.md).
- **OpenAI runner:** API/tool-call smoke passed; a complete provider-backed coding task remains unverified.
- **Claude runner:** local queue runner, not a persistent hosted worker.
- **Subagents:** native Codex project roles and bounded defaults are configured; eligible ChatGPT web sessions can be asked to delegate. Children inherit parent permissions/sandbox. The deterministic Python research worker is not a native model-backed child; provider-backed child execution and measured token/cost comparisons remain separate next steps.
- **Hugging Face:** no persistent VM or paid Job is running.
- **Computer Vision:** research and evaluation contract documented; no benchmark baseline claimed.
- **Blood:** experimental systems-language candidate only; no compiler/toolchain, dependency or project runtime adopted. See the [version-pinned pilot gates](docs/architecture/BLOOD_LANGUAGE_INTEGRATION.md).
- **Roblox:** template build CI exists; no live game publish or runtime integration claimed.
- **Steam:** documentation exists; no live Steamworks/SteamPipe integration claimed.

## Evidence policy

Primary vendor/maintainer documentation is authoritative for documented product behavior, not independent proof that our code works. Each claim needs an exact source, retrieval date, methodology and scope. See the [trusted source register](docs/references/TRUSTED_SOURCES.md) and [source verification ledger](data/research/source_verification_ledger.csv).

## Security and release control

Never commit API keys, Roblox cookies, Steamworks credentials, signing keys, private footage or private datasets. Paid compute, production publishing, account permission changes, destructive operations and governance changes require explicit approval. See [AGENTS.md](AGENTS.md) and the [operations runbook](docs/operations/OPERATIONS_RUNBOOK.md).
