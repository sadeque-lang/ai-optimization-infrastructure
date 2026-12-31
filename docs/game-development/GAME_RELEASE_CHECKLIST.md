# Game Release Checklist: Roblox and Steam

Use this as a gated checklist. CI may build and validate artifacts; publishing remains a protected manual approval step.

## Roblox experience

### Development and security
- [ ] Separate development and production places/universes where practical.
- [ ] Source scripts and shared config are versioned; place assets have clear ownership/provenance.
- [ ] Server-authoritative economy, inventory, rewards, progression and damage.
- [ ] Every RemoteEvent/RemoteFunction validates type, bounds, ownership, distance, cooldown and state.
- [ ] DataStore save/load, retry, idempotency and reconnect behavior tested.
- [ ] Mobile, desktop and target console controls/UI tested.
- [ ] Low-end device performance, memory and server script cost checked.
- [ ] Moderation, privacy disclosures and player reporting are ready.

### Build and publish
- [ ] Pinned Rojo/Rokit/Wally/Lune toolchain.
- [ ] Luau format/lint/type/test/build gates pass.
- [ ] Rojo artifact archived with commit/build ID.
- [ ] Studio playtest and multiplayer regression completed.
- [ ] Rollback version identified.
- [ ] Human approval before production publish.

## Steam co-op game

### Multiplayer and platform
- [ ] Steam App ID and depots configured in the correct partner account.
- [ ] Lobby/invite/join flow tested with real friend groups.
- [ ] Gameplay transport selected separately from Steam lobbies.
- [ ] Host loss, disconnect/reconnect, NAT, packet loss and latency tested.
- [ ] Steam Playtest child app configured for controlled external testing.
- [ ] Remote Play Together enabled only if local/shared-screen multiplayer fits.
- [ ] Controller, Steam Input, Steam Deck and display options tested as applicable.
- [ ] Crash reporting and privacy disclosures reviewed.

### Product and launch
- [ ] Core loop is understandable without developer coaching.
- [ ] First session has a memorable social moment and quick rematch.
- [ ] External playtests completed; critical first-session bugs fixed.
- [ ] Store page, capsule art, trailer and screenshots accurately represent gameplay.
- [ ] Demo/Playtest branch is stable and can be rolled back.
- [ ] Release notes, support channel and patch plan prepared.
- [ ] Human approval before SteamPipe upload or public release.

## Automation boundary
Build, test, archive, and prepare release notes automatically. Never automatically publish, submit store changes, spend money, or alter account permissions without explicit approval.
