# AI Optimization Infrastructure

**Version:** 3.3.1 · **Project snapshot:** 2 January 2027

A modular workspace for evidence-aware AI optimization, research collection, bounded AI-assisted automation, Computer Vision evaluation, and game-development workflows.

## Start here

| If you want to… | Start with |
|---|---|
| Understand the overall system | [AI Optimization Master Bundle](docs/architecture/AI_OPTIMIZATION_MASTER_BUNDLE.md) |
| Evaluate the Blood systems language | [Blood integration assessment](docs/architecture/BLOOD_LANGUAGE_INTEGRATION.md) |
| Run or audit automation | [Operations runbook](docs/operations/OPERATIONS_RUNBOOK.md) |
| Configure and use Codex project subagents | [Codex agent guide](.codex/README.md) and [agent roles](.codex/agents/) |
| Follow the engineering and inference toolkit standard | [Agent and inference toolkit adoption](docs/references/AGENT_TOOLKIT_ADOPTION.md) |
| Understand shared task and subagent controls | [Bounded delegation runtime](docs/automation/BOUNDED_SUBAGENT_RUNTIME.md) |
| Find a topic-specific guide | [Documentation index](docs/README.md) |
| See the public explanation | [Workflow engineering portal](https://ai-optimization-field-guide.vercel.app) |
| Review the complete history | [Project history and audit](docs/operations/PROJECT_HISTORY_AND_AUDIT.md) |
| Read the latest full audit | [Full project audit — 2 January 2027](docs/operations/FULL_PROJECT_AUDIT_2027-01-02.md) |

The public portal is an NOVA Mission Control dashboard with seven destination pages: Overview, Architecture, Workflows, AI Agents, Research Lab, Operations, Knowledge Base, and History & Releases. The Overview retains the local curated Q&A/search interface, six-layer architecture, automation workflows, deployment and rollback plans, 58-resource research catalogue, development logs and searchable documentation library. Its answers are static reviewed content, not a live LLM service. The production site is deployed at https://ai-optimization-field-guide.vercel.app.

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
| `docs/computer-vision/` | Computer Vision evaluation workflow |
| `docs/game-development/` | Roblox, Steam, co-op and release guidance |
| `docs/references/` | Trusted-source register and provenance policy |
| `docs/site/` | Portal information architecture |
| `docs/workstreams/` | Workstream ownership and branch map |
| `website/` | Static public field guide deployed on Vercel |

## Contributing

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

- **Collector:** latest observed scheduled AI collection and automatic review handoff passed on 1 January 2027 (runs 53195616730 and 53195783455); the latest Roblox/Steam topic snapshot remains the earlier 54-candidate run and is not a fresh 2 January collection. See `docs/research/ADAPTER_STATUS.md`.
- **Creator video research:** six Aiden Johnston transcript pages have been reviewed at text level and one additional post is metadata-only. Original media has not been watched and the profile is not exhaustively enumerated. Instagram is not scraped; see the [partial analysis](docs/research/AIDEN_JOHNSTON_VIDEO_ANALYSIS_2027-01-01.md) and [creator video pipeline](docs/automation/CREATOR_VIDEO_PIPELINE.md).
- **OpenAI runner:** API/tool-call smoke passed; a complete provider-backed coding task remains unverified. OmniRoute 3.8.57 has a pinned installer and cross-platform CI smoke test; it is not configured, started or connected to the runner.
- **Claude runner:** local queue runner, not a persistent hosted worker.
- **Subagents:** native Codex project roles and bounded defaults are configured; eligible ChatGPT web sessions can be asked to delegate. Children inherit parent permissions/sandbox. The deterministic Python research worker is not a native model-backed child; provider-backed child execution and measured token/cost comparisons remain separate next steps. Two Ponytail and five Agent Skills are installed project-locally under `.agents/skills/`; no lifecycle hooks or full bulk plugin installation is enabled.
- **Knowledge graph:** Graphify 0.9.140 CLI and skill have pinned project setup; no graph has been generated. Semantic extraction remains opt-in due to potential model/API cost.
- **Hugging Face:** no persistent VM or paid Job is running.
- **Computer Vision:** research and evaluation contract documented; no benchmark baseline claimed.
- **Blood:** experimental systems-language candidate only; no compiler/toolchain, dependency or project runtime adopted. See the [version-pinned pilot gates](docs/architecture/BLOOD_LANGUAGE_INTEGRATION.md).
- **Roblox:** template build CI exists; no live game publish or runtime integration claimed.
- **Steam:** documentation exists; no live Steamworks/SteamPipe integration claimed.

## Evidence policy

Primary vendor/maintainer documentation is authoritative for documented product behavior, not independent proof that our code works. Each claim needs an exact source, retrieval date, methodology and scope. See the [trusted source register](docs/references/TRUSTED_SOURCES.md) and [source verification ledger](data/research/source_verification_ledger.csv).

## Security and release control

Never commit API keys, Roblox cookies, Steamworks credentials, signing keys, private footage or private datasets. Paid compute, production publishing, account permission changes, destructive operations and governance changes require explicit approval. See [AGENTS.md](AGENTS.md) and the [operations runbook](docs/operations/OPERATIONS_RUNBOOK.md).


## Computer Vision workstream

Computer Vision is a first-class project track covering image/video understanding, detection and segmentation, pose/keypoints, gesture recognition, tracking, OCR, edge inference and real-time camera systems.

**It's Giving belongs to this Computer Vision track and is maintained in a separate application repository.** This repository does not own or modify its application source. It maintains the shared research register, dataset/license reviews, benchmark methodology, reproducible evaluation contracts and deployment guidance. Link the dedicated app repository when its canonical URL is confirmed.

See [the Computer Vision workflow](docs/computer-vision/COMPUTER_VISION_WORKFLOW.md) for the shared evaluation and safety requirements.
