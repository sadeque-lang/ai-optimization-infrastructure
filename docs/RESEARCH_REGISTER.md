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
