# Roblox workflow audit

## Platform and tooling
- Roblox Studio + Luau are the runtime/editor baseline.
- Rojo is the source sync/build option; choose partially managed mode first unless the asset pipeline is deliberately fully managed.
- Pin Rojo/Rokit/Wally/Lune and formatting/lint/type tooling. Keep the source repository as the recovery point.
- Studio MCP is an interactive development bridge, not a CI substitute. Use development places, trusted clients and reviewed diffs.

## Security and reliability gates
- Server-authoritative economy, inventory, progression, rewards, damage and matchmaking state.
- Validate every client-originated remote: type, range, ownership, cooldown, state transition and distance where applicable.
- Make persistence idempotent and explicitly handle retries/failures.
- Test DataStore, reconnects, character lifecycle, physics, mobile UI, 2+ clients and low-end devices.
- Build `.rbxl` artifacts in CI; production publishing remains manual and protected.

## Recheck scope (2026-12-31)
Official Creator Hub docs reviewed: https://create.roblox.com/docs/studio/mcp ; https://create.roblox.com/docs/studio/mcp-open-cloud ; https://create.roblox.com/docs/ai/accelerated-workflows ; https://create.roblox.com/docs/scripting/security/security-tactics ; https://create.roblox.com/docs/projects/rojo .

## Not yet verified
No live Studio session, place, DataStore, remote-event exploit test, live multiplayer session or production experience was audited. This is a documented platform/workflow review, not a game-specific security certification.


## CI foundation added in PR

The Roblox template quality workflow now pins StyLua 2.7.0 and Selene 0.33.0 alongside the existing Rokit toolchain, checks formatting and lint, runs a Lune test for deterministic server-owned round-state transitions, and builds the `.rbxl` artifact. This is a CI foundation only: no live Studio playtest, multiplayer, DataStore, exploit test or production publishing is claimed. Luau type analysis and secret scanning remain follow-up items until separately integrated and verified.
