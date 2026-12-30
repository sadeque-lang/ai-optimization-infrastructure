# Game Development Workflow: Roblox + Steam Co-op

## Roblox recommended baseline
- Roblox Studio + Luau.
- Partially managed Rojo: Git is source of truth for scripts/config; Studio remains source of truth for place assets and Team Create collaboration.
- Rokit pins tool versions; Wally manages community packages; Lune supports standalone Luau automation where compatible.
- StyLua formats, Selene lints, Luau Language Server provides editor diagnostics.
- CI runs format/lint/type/test/build and retains .rbxl artifacts. Publishing is separate and manually approved.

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

### Prototype loop
1. One-sentence hook; one 30-second core loop.
2. Greybox one map, one objective, one hazard, one failure/recovery and one rematch trigger.
3. Test with 3–6 external players.
4. Track time-to-first-fun, onboarding confusion, session length, rematch intent, disconnects and memorable moments.
5. Add content only after repeatable social moments appear.
6. Start store-page/demo/trailer validation when the hook is understandable.

### Steam integration
Steamworks app setup; lobbies/invites/presence; suitable networking transport; reconnect and host-loss behavior; controller/input; crash reports; optional achievements/cloud saves. Use Steam Playtest for controlled testing. Remote Play Together fits local multiplayer/shared-screen games: friends stream the host's session, so it does not replace online multiplayer networking.

### AI production automation
Use agents for scoped code patches, test scaffolds, placeholder assets, issue drafts and playtest synthesis. CI gates every code change. Human review remains required for fun, accessibility, originality, asset licensing, store claims and release decisions.

## Backlog
P0: pinned toolchain, repo template, lint/type/test/build CI, secret scanning.
P1: smoke tests, save/load, deterministic replay, multiplayer disconnect/reconnect, playtest feedback intake.
P2: asset validation, performance budgets, release candidate packaging.
Never auto-publish production builds.
