# Game Development Workflow: Roblox + Steam Co-op

## Roblox recommended baseline
- Roblox Studio + Luau.
- Partially managed Rojo: Git is source of truth for code; Roblox places/assets remain in Studio and Team Create. Roblox Creator Hub recommends this arrangement for most teams using Git. Rojo is community-maintained, so pin and test versions.
- Pin Rojo, Wally and Lune per project with Rokit; use Wally for packages and Lune for standalone automation where suitable.
- StyLua formats, Selene lints, Luau Language Server provides editor diagnostics.
- CI runs format/lint/type/test/build and retains .rbxl artifacts. Publishing is separate and manually approved.

### AI-assisted Studio loop
Roblox Studio's built-in local MCP server can connect an AI client to Studio over stdio. Current documented capabilities include script read/search/grep and multi-edit, DataModel exploration, playtest control, asset search/insertion, AI asset generation, and targeting multiple Studio instances with an explicit studio_id. Capabilities evolve; check current Creator Hub docs before automating against tool names.

Safe loop:
1. Create a development place and commit/export a baseline.
2. Connect one trusted MCP client; explicitly select the intended Studio instance.
3. Ask the agent to inspect and plan before editing.
4. Apply small changes; run playtests and inspect output.
5. Export/sync to Git, inspect diffs, run tests and CI.
6. Publish only from a protected release workflow with human approval.

### CI sequence
1. Checkout; install pinned toolchain.
2. Install Wally dependencies if used.
3. Run StyLua check, Selene and configured Luau analysis.
4. Run unit tests in a compatible harness; mock platform services for fast tests.
5. Run Rojo build and upload .rbxl.
6. Run Studio integration/multiplayer tests separately for DataStore, RemoteEvents, physics, UI and lifecycle behavior.

### Runtime safety
Server-authoritative currency, inventory, progression, rewards and damage. Validate all client remotes server-side: schema, range, ownership, cooldown/rate, distance and legal state transitions. Make persistence idempotent. Profile low-end devices, memory, replication and server script cost.

## Steam co-op / friendslop workflow
Prototype one compelling social loop before producing content. The loop should be legible in a short clip, create stories through cooperation or funny failure, and restart quickly.

### Engine selection spike
Compare Unity, Godot and Unreal using a 2–3 day multiplayer prototype. Measure iteration speed, build time, networking stability, input support, CI complexity and team familiarity. Avoid multi-engine abstraction until a real project requires it.

### Steam session architecture
Steam lobbies provide grouping, discovery, metadata and invites; gameplay still needs a separate networking transport or dedicated server. Design disconnect, host-loss, reconnect, NAT and packet-loss behavior before content production. Remote Play Together is appropriate for local multiplayer/shared-screen designs: only the host needs to own/install the game and invited friends connect via streaming. It is not a replacement for online multiplayer transport. Use Steam Playtest for controlled external testing.

### Market research: don't mistake category growth for easy entry
Newzoo's December 2026 article defines friendslop as low-cost, PC-first co-op and tracks a basket of 24 titles because there is no industry-wide definition. It estimates about $690M in digital revenue across six Western markets from Jan 2024 to Oct 2026; the 2026 Jan-Oct segment is $237M. The basket is concentrated: Schedule I, R.E.P.O. and PEAK account for nearly half of tracked revenue. Newzoo says a typical title earns about 60% of lifetime revenue in its first three months. This is a defined 24-game sample, not the entire genre.

Solarsuit Analytics' Oct 28, 2026 report uses its own Steam database snapshot and a tag + manual-description definition. It reports 444 releases since Jan 2025 through Sep 2026 and 1,109 games in development. At equal wishlist rank, 7/10 tracked friendslop games started lower in Top Sellers than a typical game. The author discloses that some groups are small and virality is inferred through wishlist growth rather than observed directly. Treat it as secondary market research, not a guaranteed launch recipe.

Practical implications:
- Do not clone a hit because the category is growing. Build a distinct mechanic and visual identity.
- Test whether strangers understand the hook from a short clip.
- Build a minimal Steam page and collect demo/playtest feedback before content scope expands.
- Keep a playable release candidate close if a clip gains traction, but never ship broken networking to chase a trend.
- Track wishlist velocity, demo conversion, playtest completion, first-session failure, review quality and cohort retention.

### AI production automation
Use agents for scoped code patches, test scaffolds, placeholder assets, issue drafts and playtest synthesis. CI gates every code change. Human review remains required for fun, accessibility, originality, asset licensing, store claims and release decisions.

## Backlog
P0: pinned Rojo/Wally/Lune/StyLua/Selene toolchain, template, Luau formatting/lint, pure round-state transition test and Rojo build are now in the PR validation path; Luau type analysis and secret scanning remain outstanding.
P1: smoke tests, save/load, deterministic replay, multiplayer disconnect/reconnect, playtest feedback intake.
P2: asset validation, performance budgets, release candidate packaging.
Never auto-publish production builds.

### Steam Playtest and relay networking
Steam Playtest uses a separate child App ID associated with the main game. It allows gated external testing without mixing the playtest app's review/wishlist signals with the main app. Use it for controlled sessions and capacity-managed playtests.

Steam lobbies provide discovery, grouping and invites, while gameplay packets use a separate networking API or dedicated server. Evaluate SteamNetworkingMessages / SteamNetworkingSockets and Steam Datagram Relay for P2P or dedicated-server transport. Relay can hide player/server IP addresses and sometimes improve routing. Avoid the older deprecated ISteamNetworking API for new work.

References:
- https://partner.steamgames.com/doc/features/playtest
- https://partner.steamgames.com/doc/features/multiplayer/networking
- https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay

