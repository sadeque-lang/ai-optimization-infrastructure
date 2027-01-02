# Full project audit — 2 January 2027

**Audit baseline:** `main` at `77291da7bb6d66f66c07827711c6a91875a136b9`  
**Production website source:** `264e79b919013ea619c24051ed3293382d0ad05e`  
**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure  
**Production site:** https://ai-optimization-field-guide.vercel.app

## Executive result

The repository is a governed, evidence-aware automation foundation with working research collection, artifact review, repository quality CI, a bounded OpenAI runner prototype, a Roblox starter build, and a static production portal. It is **not** yet a fully autonomous production platform. The latest main quality run passed, and Vercel reports the current production deployment READY. The site has not received independent browser/image-fetch QA in this environment.

This audit distinguishes implementation, workflow execution, artifact creation, source verification, runtime integration and production behavior. A green CI run or READY deployment is not proof of every downstream behavior.

## Repository and governance

- Public repository; protected `main`; 241 tracked tree entries at the baseline.
- Nine GitHub Actions workflows: quality, Vercel deployment, nightly collector, topic research, research review, Roblox template build, OpenAI runner, context compaction and merged-branch cleanup.
- Main quality run [53289154482](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53289154482) passed on baseline main. It compiles Python, parses workflow YAML, runs tests in a network-isolated bubblewrap sandbox, validates JSON, checks browser JavaScript syntax, and validates portal data, links and destination pages.
- Stale PRs #157 (outdated generated context) and #160 (superseded homepage branch) were closed with explanations. Their branches were retained; no unmerged branch data was deleted.
- The short root-level `docs/*.md` files containing “Moved” notices are intentional compatibility pointers. Canonical guides live under categorized subdirectories; these are not missing documents.
- Main had no dependency-update automation. This audit adds weekly Dependabot checks for pip and GitHub Actions, with automatic major updates disabled after four major proposals were closed without merging. The compatible `actions/download-artifact` v4.3.0 minor update merged in PR #174 after CI passed; PR #177 removed optional labels that the repository had not defined. Security scanning and repository secret-scanning settings still require account-level verification.

## Release and website

- Vercel project: `ai-optimization-field-guide`; stable aliases: `ai-optimization-field-guide.vercel.app` and `ai-optimization-field-guide-azman-sadeque.vercel.app`.
- Latest production deployment: [READY deployment](https://vercel.com/azman-sadeque/ai-optimization-field-guide/4TMQctgLepi4sJfFh1sYGfXyZXGY), ID `dpl_4TMQctgLepi4sJfFh1sYGfXyZXGY`, built from main commit `264e79b919013ea619c24051ed3293382d0ad05e`. The deployment inventory contains 20 files, including `index.html`, `home.css`, all seven destination pages, `field-guide.html`, `portal-data.js` and observatory assets.
- Main changes after the deployed website commit include documentation, metadata and automation hardening; no website source change occurred after that deployed commit.
- The root page is the NOVA-inspired Mission Control dashboard. Seven destination pages and the detailed legacy field guide at `/field-guide.html` remain present.
- The visual-depth pass uses NASA Visible Earth imagery and remote Unsplash CDN images. These are hotlinked, not vendored. External image delivery, mobile browser rendering, keyboard interaction, accessibility and screenshot regression are **not** verified by the deployment metadata.
- Dashboard counts and status labels are static explanatory summaries, not live telemetry. The Ask/search interface is curated local content, not a live LLM service.
- Vercel Web Analytics is disabled in the inspected project metadata. SSO protection is enabled for deployments except custom domains; password protection is disabled.

## Automation and workflow evidence

### Research collector and review

- Latest observed scheduled AI collector run: [53195616730](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195616730), `schedule`, success on main commit `0485c7fa5c42278af7468ae82f5722d9a309157c`. Artifact `research-snapshot-53195616730` (108,095 bytes) was uploaded and had not expired at audit time.
- Automatic review handoff: [53195783455](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53195783455), success. Artifact `research-review-53195783455` (89,305 bytes) was uploaded. The handoff is deterministic and review-only; it does not call an LLM, write repository files or promote source trust.
- Adapters implemented: RSS/Atom, arXiv public API and GitHub repository search. YouTube and Instagram collectors are disabled/not implemented. Steam sales/partner analytics and Roblox analytics are not implemented.
- The expanded Roblox/Steam discovery workflow passed at [53293528649](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293528649), with review [53293618477](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293618477). The first expanded run produced 81 candidates (31 Roblox, 48 Steam, 2 misclassified AI research). After PR #185 corrected `GodotSteam` routing and filtered obvious exploit/cheat/browser-script/GTA VI noise, fresh run [53293874067](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293874067) produced 76 candidates (25 Roblox, 51 Steam), with review [53293975886](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293975886). All 76 remain `candidate_unverified`; no candidate is installed or adopted.
- Collector discovery scores are triage heuristics, not evidence grades. Artifact existence does not mean the underlying records were individually verified.

### OpenAI runner and delegation

- The manual OpenAI workflow uses the Responses API and bounded file tools, with test-after-final-patch, path restrictions and a review-only artifact. Its configured model ID `gpt-6-luna` appears in the current OpenAI API model catalogue; account-level model access and the existence/validity of `OPENAI_API_KEY` cannot be read from repository metadata.
- The previous hosted smoke proves authentication and one allowlisted read only. A complete provider-backed coding task with a reviewed patch remains outstanding. The API credential was previously reported revoked; confirm a replacement secret before dispatching.
- Codex project roles and a deterministic delegation contract are configured. Provider-backed child execution, isolated traces and measured token/cost savings are not demonstrated. Native subagents inherit the parent environment; TOML instructions are not an OS security boundary.
- The Claude runner is local CLI automation, not a persistent hosted service. Hugging Face has no persistent VM/job; a prior attempt returned HTTP 402.

### Roblox and Steam

- Roblox: Rojo/Luau starter, pinned toolchain and CI `.rbxl` artifact build exist. No live Studio playtest, multiplayer, DataStore, exploit-resistance or production publishing validation is claimed.
- Current Creator Hub docs describe a built-in local Studio MCP server using stdio. It can interact with the connected Studio session, including reading/editing scripts, running Luau and playtesting; it can access any place the user can open in Studio. Connect only trusted clients, use a development place and review diffs before publishing.
- Roblox remote inputs must be validated server-side; server authority plus client prediction is the current recommended foundation for competitive movement-heavy experiences.
- Steam: no Steamworks partner integration, App ID, SteamPipe or public release automation is configured. Lobbies are a grouping/discovery layer; choose gameplay transport separately. Steam Playtest uses an associated child App ID for gated testing without conflating the main game's review/wishlist activity.

### Computer Vision and Blood

- Computer Vision is a first-class shared research/evaluation workstream. It's Giving remains a separate application repository and was not touched here.
- No dataset has been downloaded into this repository and no real-world model baseline, FPS, p95 latency, memory or gesture-error rate is claimed.
- Qualcomm Jester has 148,092 labeled clips across 27 gesture classes and is offered under a research-use license agreement; do not assume commercial redistribution or use rights.
- The Roboflow EgoHands listing describes a CC BY 4.0 derivative dataset, but that does not independently settle rights for every original source asset. Review the exact dataset version and original paper/license before use.
- HaGRID license/redistribution terms were not revalidated in this audit. Treat it as a candidate pending direct license confirmation.
- Blood remains an experimental early-pre-alpha language candidate; no compiler, runtime or dependency has been adopted.

## Defects and changes made in this audit branch

1. Updated project version metadata from 3.3.0/3.2.0 drift to 3.3.1 across README, package metadata and collector config.
2. Updated README snapshot date and current collector status.
3. Added ignore rules for generated `data/research.csv` and `reports/` so artifact outputs are less likely to be committed accidentally.
4. Reduced context compaction from every 15 minutes to weekly Sunday 21:00 UTC, after the Sunday topic-research window. Relevant documentation pushes and manual dispatch still trigger it. Updated its unit assertion and operator docs.
5. Added weekly Dependabot update checks for pip and GitHub Actions.
6. Closed stale PRs #157 and #160 without deleting their branches.
7. Prepared current audit, source register, project history, documentation index and public portal history updates.

## Remaining gates — do not overstate

| Priority | Required evidence | Current state |
|---|---|---|
| P0 | Confirm new GitHub Actions secret for OpenAI, then run one complete bounded task and review its artifact | Pending |
| P0 | Run fresh Roblox/Steam topic collection and inspect the review artifact | Pending; previous 54 leads remain unverified |
| P0 | Browser-check production routes, mobile layout, remote image loads, keyboard focus and accessibility | Pending |
| P1 | Add measured CV baseline on a fixed licensed dataset/split and target hardware | Pending |
| P1 | Studio runtime tests: remotes, server authority, DataStore, reconnect and exploit validation | Pending |
| P1 | Steam prototype: lobby plus transport, host-loss/reconnect, playtest and release checks | Pending |
| P1 | Verify GitHub secret-scanning/Dependabot alert settings and complete a credential scan | Account-level checks pending |
| P2 | Compare single-agent and delegated runs using actual provider token/cost telemetry | Pending |

## Fresh primary-source references checked

- OpenAI model catalogue: https://developers.openai.com/api/docs/models
- OpenAI model selection: https://developers.openai.com/api/docs/guides/model-selection
- Roblox Studio MCP: https://create.roblox.com/docs/studio/mcp
- Roblox AI workflows: https://create.roblox.com/docs/ai/accelerated-workflows
- Roblox Assistant: https://create.roblox.com/docs/assistant/guide
- Roblox server authority: https://create.roblox.com/docs/projects/server-authority
- Roblox remote events: https://create.roblox.com/docs/scripting/events/remote
- Roblox client/server boundary: https://create.roblox.com/docs/scripting/security/client-server-boundary
- Steam Playtest: https://partner.steamgames.com/doc/features/playtest
- Steam lobbies: https://partner.steamgames.com/doc/features/multiplayer/matchmaking
- Steam Networking: https://partner.steamgames.com/doc/features/multiplayer/networking
- Qualcomm Jester: https://www.qualcomm.com/developer/software/jester-dataset
- EgoHands derivative listing: https://universe.roboflow.com/brad-dwyer/egohands-public

## Audit acceptance

The full audit PR #166 passed repository quality CI [53290235950](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53290235950) and Vercel production [53290235955](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53290235955); deployment `dpl_4TMQctgLepi4sJfFh1sYGfXyZXGY` is READY. Compact master PR #172 and Dependabot policy PR #173 also passed their required quality checks. The website deployment should only be considered updated if a new production deployment is tied to the merged main SHA. This audit does not claim browser QA, external image delivery, new research collection, provider-backed OpenAI execution, live game integration or measured CV performance unless a later run records that evidence.


## Fresh Roblox / Steam research evidence — 2 January 2027

- Focused search lanes were added for `Roblox MCP`, `GodotSteam` and `Steam P2P`.
- The initial expanded run produced 81 unverified candidates. It exposed a classification defect for compound `GodotSteam` names and precision-filter gaps.
- PR #185 corrected GodotSteam topic routing and added regression filters for exploit/executor, aim-trainer, script-free, anti-AFK, browser-userscript and unrelated game/mod noise. Repository quality passed [53293834424](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293834424).
- The post-fix hosted collection [53293874067](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293874067) and automatic review [53293975886](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53293975886) passed. Manifest: 76 candidates (25 Roblox, 51 Steam), all unverified; source DB read-only.
- Second-wave source checks were added for studstax, Roblue, Godot Online & WebRTC Voice Chat, and Edgegap's GodotSteam server sample in PR #186. Roblue has no detected license; native binaries and API/credential boundaries on the other candidates remain separate review gates.
- The next priority is reproducing Godot Multiplayer Starter's host/client/bot and network-impairment tests, then testing Roblox Studio's official agent plugin in a disposable place. Neither can be truthfully called complete without a local Windows/Studio/Godot environment.


## Addendum — agent and inference toolkit review (2 January 2027)

Four upstream projects supplied by the owner were reviewed and documented:
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute): optional gateway evaluation candidate; not installed or connected. Direct OpenAI runner remains unchanged pending security and same-task benchmark.
- [Ponytail](https://github.com/dietrichgebert/ponytail): selected minimal-change, whole-path review, technical-debt ranking and isolated task-to-PR practices adopted as policy. Upstream benchmarks are not project measurements.
- [Agent Skills](https://github.com/addyosmani/agent-skills): selected spec, planning, incremental implementation, TDD, source-driven and independent-review practices adopted in repository guidance. No bulk installation.
- [Graphify](https://github.com/Graphify-Labs/graphify): local scrubbed-corpus pilot candidate; no installation or graph generation.

Canonical details, licensing indications, exclusions and acceptance gates: [Agent and inference toolkit adoption](../references/AGENT_TOOLKIT_ADOPTION.md).

No external code was vendored, no API credential was accessed, no paid compute was started, and no tool integration or performance improvement is claimed.
