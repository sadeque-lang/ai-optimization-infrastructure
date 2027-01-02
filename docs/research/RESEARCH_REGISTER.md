# Research Register — 2026-12-31

| Topic | Source | Classification | Notes |
|---|---|---|---|
| Roblox Studio MCP | https://create.roblox.com/docs/studio/mcp | Official | Local stdio MCP; scripts, DataModel, asset tools, playtests, multiple Studio instances. Broad edit reach: trust boundary matters. |
| AI on Roblox | https://create.roblox.com/docs/ai/accelerated-workflows | Official | AI-assisted build workflow and Studio MCP setup. |
| Rojo | https://create.roblox.com/docs/projects/rojo | Official | Community-maintained file-first sync/build tool; partial/fully managed modes and Rokit pinning. |
| Steam lobbies | https://partner.steamgames.com/doc/features/multiplayer/matchmaking | Official | Lobby discovery/grouping; actual game session networking remains a separate design choice. |
| Steam Remote Play | https://partner.steamgames.com/doc/features/remoteplay | Official | Invited friends can join host local multiplayer through streaming; host owns/installs game. |
| Newzoo 2026 market report | https://newzoo.com/articles/games-market-2026-trends | Secondary market data | Dec 8, 2026; 24-title friendslop basket, 6 Western markets for revenue and 37 markets for MAU. Basket is hit-concentrated. |
| Solarsuit friendslop analysis | https://analytics.solarsuit.games/posts/friendslop-virality-to-sales | Secondary market data | Oct 28, 2026 Steam database snapshot; custom tag/manual description cohort, small subgroup caveats, virality inferred indirectly. |
| How To Market A Game | https://howtomarketagame.com/2026/07/30/is-friendslop-saturated/ | Secondary analysis | Co-op concurrency trend for a selected set of titles; do not treat as sales data. |
| GameCI | https://game.ci/docs/github/getting-started/ | Project documentation | Unity CI; check licensing and runner constraints. |

## Research hygiene
- Distinguish official capability documentation from third-party market estimates.
- Store retrieval date and methodology alongside numeric claims.
- Do not use market estimates as a forecast for a new project.
- Recheck tool versions before pinning; the platform documentation is rolling.


| Steam Playtest | https://partner.steamgames.com/doc/features/playtest | Official | Separate child App ID; gate playtest access and avoid mixing test feedback with main app review/wishlist signals. |
| Steam Networking | https://partner.steamgames.com/doc/features/multiplayer/networking | Official | SteamNetworkingMessages and SteamNetworkingSockets; newer APIs and relay support. |
| Steam Datagram Relay | https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay | Official | Relay can protect player/server IPs and improve routing; evaluate for P2P and dedicated servers. |


## Computer Vision sources (opened 2026-12-31)

| Topic | Source | Classification | Notes |
|---|---|---|---|
| PyTorch vision | https://github.com/pytorch/vision | Official project | Core image/video transforms and pretrained vision models; pin versions with PyTorch. |
| OpenCV | https://github.com/opencv/opencv | Official project | Image/video I/O and classical CV primitives; profile pipeline cost end-to-end. |
| timm | https://github.com/huggingface/pytorch-image-models | Official project | Model/backbone collection; check each checkpoint's provenance and license. |
| Transformers | https://github.com/huggingface/transformers | Official project | Vision and vision-language model implementations; check model cards and weight terms. |
| RF-DETR | https://github.com/roboflow/rf-detr | Official project | Detection/segmentation/keypoint model family; benchmark numbers depend on hardware/runtime and variant licenses. |
| supervision | https://github.com/roboflow/supervision | Official project | Video/detection visualization, tracking utilities and metrics. |
| FiftyOne | https://github.com/voxel51/fiftyone | Official project | Dataset inspection and evaluation tooling. |
| Roblox Studio MCP | https://create.roblox.com/docs/studio/mcp | Official | Rechecked 2026-12-31; local MCP can affect any Studio place user can open. |
| Roblox MCP Open Cloud | https://create.roblox.com/docs/studio/mcp-open-cloud | Official | Permission scopes controlled per game by the user; client cannot self-enable scopes. |
| Steam Playtest | https://partner.steamgames.com/doc/features/playtest | Official | Rechecked 2026-12-31; separate child App ID and gated access. |
| Steam Networking | https://partner.steamgames.com/doc/features/multiplayer/networking | Official | Rechecked 2026-12-31; select transport separately from lobby discovery. |
| Steam Datagram Relay | https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay | Official | Rechecked 2026-12-31; relay protects endpoint IPs and may improve routing. |
| Steam Remote Play | https://partner.steamgames.com/doc/features/remoteplay | Official | Rechecked 2026-12-31; Remote Play Together is host-streamed local multiplayer. |
| Newzoo friendslop 2026 | https://newzoo.com/articles/games-market-2026-trends | Secondary market data | Dec 2026; 24-title basket, six-market digital revenue, 37-market MAU; hit concentration explicit. |
| Solarsuit friendslop | https://analytics.solarsuit.games/posts/friendslop-virality-to-sales | Secondary market data | Oct 28 2026; self-collected Steam database, tagged/manual cohort, analyst caveats disclosed. |
| Roblox platform usage | https://newzoo.com/articles/games-market-2026-trends | Secondary market data | Dec 2026: 7.38B PC/console play hours Jan–Oct 2026 (+7.1% YoY) in 37 tracked markets, excluding China and India; not global first-party Roblox analytics. |


## New resource batch — 31 December 2026

The portal redesign adds 19 newly checked resource records (ledger IDs 50–68):
- Official Roblox Creators videos for AI-assisted game development and Studio MCP setup.
- Community Roblox full-workflow tutorials (SyphoDev, fwjelaa, StackdAI), classified as community learning material.
- Official Roblox Studio MCP Open Cloud guide and official MIT Studio Agent Plugin repository.
- Community MIT Roblox Hub and BloxForge repositories; audit code, tool permissions and dependencies before use.
- OpenAI agent evaluation guide and Anthropic Claude Code hooks reference.
- Langfuse and Google Cloud evaluation walkthrough videos.
- vLLM Mooncake engineering report and LangChain agent-stack comparison.
- Ultralytics YOLO26 deployment articles/videos and repository (AGPL-3.0; review commercial terms).

See [full resource catalog](RESOURCE_CATALOG_2026-12-31.md) for source dates, descriptions and caveats. These are source/metadata checks, not endorsements or evidence that any integration has been implemented. Vendor benchmark claims remain vendor-reported until reproduced on the target workload and hardware.


Additional current OpenAI references added 31 December 2026: [Agents SDK guide](https://developers.openai.com/api/docs/guides/agents/sdk), [Agents API tracing](https://developers.openai.com/api/docs/guides/agents-api/tracing), and [AgentKit lifecycle notice](https://openai.com/index/introducing-agentkit/). The AgentKit page's 2026-06-03 update records the 2026-11-30 wind-down of Agent Builder and Evals; prefer current code-first Agents SDK docs for new code-based workflows. See ledger IDs 69–71.


## Creator video research — partial transcript review, 1 January 2027

- Six relevant Aiden Johnston transcript pages were reviewed at text level: day 72 (AI stack), day 80 (editing), day 84 (authorized app reverse-engineering discussion), day 88 (overnight agents), day 90 (agent authority/sandbox), and the DARE/trial-Reels video.
- One additional post, day 147, remains metadata-only. The Instagram profile cannot be enumerated in this research session; the six transcript pages are not a complete account audit, and no original video media was watched.
- See [Aiden Johnston video analysis](AIDEN_JOHNSTON_VIDEO_ANALYSIS_2027-01-01.md), [creator video pipeline](../automation/CREATOR_VIDEO_PIPELINE.md), and [social-video source queue](../../data/research/social_video_sources.csv).

### Similar creators and learning resources

| Creator / source | Focus | Resource |
|---|---|---|
| Nick Saraev (@nick_saraev) | n8n workflows and practical automation | https://n8n.io/creators/nicksaraev/ |
| Nate Herk (@nateherkai) | n8n agents, memory, multi-agent systems and human-in-the-loop | https://www.nateherk.com/about |
| Riley Brown (@realrileybrown) | AI app building, iteration and Codex workflows | https://www.youtube.com/watch?v=SD5E3xdEXuQ |
| Keeran (@keeran.ai) | Claude skills and programmatic content workflows | https://keeranai.com/about |
| Duke Pan / FryingPan | Software-engineering AI workflows and manager-worker patterns | https://www.youtube.com/@FryingPan |
| n8n | AI-assisted workflow building with permissions and manual handoff | https://www.youtube.com/watch?v=7ilQMzKZ1cg |

### Candidate repositories and tools

- T3 Code — https://github.com/pingdotgg/t3code (MIT; optional local coding-agent control plane).
- WhisperX — https://github.com/m-bain/whisperX (BSD-2-Clause; word-level ASR/alignment candidate).
- REA — https://github.com/morluto/rea (MIT; authorized, read-only app/binary inspection only).
- n8n — https://github.com/n8n-io/n8n (fair-code; review Sustainable Use License, not OSI open source).
- FFmpeg — https://github.com/FFmpeg/FFmpeg (most files LGPL v2.1+; optional GPL components require --enable-gpl).
- Keeran.ai skills — https://github.com/kjagsadvisors/keeran.ai (MIT; inspect each skill's commands and permissions before installation).

n8n is fair-code: most source files use the Sustainable Use License, while .ee files/directories require a separate Enterprise license. See the source ledger for license checks.
- Dare MCP — https://trydare.com/mcp (credit-based product; no credits spent and no integration adopted).

These are learning leads, not endorsements or adopted dependencies. See the creator-video analysis for source-by-source caveats and verification gates.


## Platform source refresh — 2 January 2027

The following official sources were rechecked for current platform capabilities. These are source-backed workflow updates, not evidence that this repository has completed a live integration.

- **OpenAI API models:** the current catalogue lists `gpt-6-luna`, matching the configured bounded-runner model identifier. Model catalogue presence does not prove the linked API account can access the model or that the Actions secret is valid. https://developers.openai.com/api/docs/models
- **Roblox Studio MCP:** the built-in Studio MCP server uses local stdio and can interact with a connected Studio session. It can reach any place the connected user can open; use trusted clients, a development place, source-control checkpoints and reviewed diffs. https://create.roblox.com/docs/studio/mcp
- **Roblox AI workflows / Assistant:** Creator Hub documents direct DataModel and script operations, asset/material/model generation and playtest assistance. Generated content still requires quality, safety and rights review. https://create.roblox.com/docs/ai/accelerated-workflows and https://create.roblox.com/docs/assistant/guide
- **Roblox multiplayer:** validate every client-originated remote input server-side; evaluate server authority with client prediction for suitable movement-heavy/competitive games. https://create.roblox.com/docs/scripting/security/client-server-boundary and https://create.roblox.com/docs/projects/server-authority
- **Steam:** treat lobbies as discovery/grouping, not the gameplay transport. Choose Steam Networking or another transport separately and validate reconnect/host-loss. Steam Playtest uses an associated child App ID for gated testing. https://partner.steamgames.com/doc/features/multiplayer/matchmaking, https://partner.steamgames.com/doc/features/multiplayer/networking, https://partner.steamgames.com/doc/features/playtest
- **Computer Vision data rights:** Qualcomm Jester is research-use licensed; do not assume commercial use. Roboflow's EgoHands derivative CC BY 4.0 listing does not automatically settle rights for every original source asset. HaGRID terms were not revalidated in this pass. No dataset was downloaded or promoted to approved use.
