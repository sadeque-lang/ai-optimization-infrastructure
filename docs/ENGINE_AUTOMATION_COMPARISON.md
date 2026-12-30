# Engine Automation Comparison: Roblox, Godot, Unity

This is a workflow comparison, not a final engine selection. Steam is the distribution/social platform; it does not force a particular engine.

| Path | Fastest automation strengths | CI / licensing friction | Best fit to test first |
|---|---|---|---|
| Roblox Studio + Luau | Built-in Studio MCP can inspect/edit scripts, manipulate DataModel/assets and run playtests; Rojo + Git enables code review and reproducible builds. | Platform-specific publishing and Studio integration; MCP can edit any place the client can open, so isolate development places. | Roblox-native social/UGC game. |
| Godot | Open-source engine; command-line headless testing/export; lightweight iteration and no Unity license activation step. | Export templates and project presets still need setup; headless runtime tests do not replace real multiplayer playtests. | Small PC co-op prototype where low-cost CI matters. |
| Unity | Broad asset/plugin/networking ecosystem; GameCI provides GitHub Actions test/build workflows. | GameCI requires Unity license activation and GitHub secrets; builds need more setup and runner time. | Team already knows Unity or depends on a specific Unity package. |

## Recommended 2–3 day engine spike for Steam co-op

Build the same tiny prototype in the two most plausible engines rather than choosing by reputation:
- one room, 2–4 players, one shared physics object, one objective, one failure/recovery path;
- invite/join, host disconnect, reconnect, controller input and 60-second repeat loop;
- capture build time, clean-machine setup time, crash rate, network feel, testability and time to modify the core mechanic.

Choose the engine that makes iteration and multiplayer reliability easiest for the actual team. Do not build cross-engine abstractions during the spike.

## Automation references
- Godot headless command-line testing/export: https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
- GameCI Unity GitHub Actions: https://game.ci/docs/github/getting-started/
- GameCI Unity license activation: https://game.ci/docs/github/activation/
- Roblox Studio MCP: https://create.roblox.com/docs/studio/mcp
- Roblox Rojo: https://create.roblox.com/docs/projects/rojo


## Steam platform note
Steamworks is not an engine. For co-op, use Steam Playtest (separate child App ID) to gate external tests; use Steam lobbies for grouping/invites and select a separate gameplay transport. Evaluate SteamNetworkingMessages / SteamNetworkingSockets and Steam Datagram Relay for peer or dedicated-server traffic. The older ISteamNetworking API is deprecated.

- https://partner.steamgames.com/doc/features/playtest
- https://partner.steamgames.com/doc/features/multiplayer/networking
- https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay
