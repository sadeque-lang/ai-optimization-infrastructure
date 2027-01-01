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


## Creator video source intake — 1 January 2027

- [Aiden Johnston (@aidendjohnston)](https://www.instagram.com/aidendjohnston/) is registered as a community creator source for AI-assisted development and optimization research.
- Only one indexed post mirror was discoverable in this audit: [day 147](https://imginn.com/p/DhMZBU0Trgd/), dated 21 December 2026. The post media and profile listing were inaccessible. No transcript, frames, OCR or video-specific findings are available.
- Comments raise questions about package-download thresholds, hardware and token usage; these are commenter statements, not creator claims. See the [evidence-limited review](INSTAGRAM_AIDENDJOHNSTON_REVIEW_2027-01-01.md) and [social-video queue](../../data/research/social_video_sources.csv).
- Status: metadata-only; all video analysis remains pending accessible original media.
