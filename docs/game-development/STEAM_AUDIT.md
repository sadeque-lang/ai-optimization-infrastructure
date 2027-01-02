# Steam and multiplayer workflow audit

## Platform architecture
- Steam lobbies provide discovery, grouping and invite flows; choose gameplay packet transport separately.
- Evaluate SteamNetworkingSockets/Messages and Steam Datagram Relay against engine networking or dedicated servers using party size, latency, NAT, reconnect, persistence and cheat-resistance requirements.
- Steam Playtest uses a separate child App ID for gated external testing.
- Remote Play Together is host-streamed local/shared-screen multiplayer; it is not a replacement for online networking.

## Release and test gates
- Test join/invite, host loss, disconnect/reconnect, NAT traversal, packet loss, latency, controller and Steam Deck support as relevant.
- Capture crash-free sessions, reconnect success, session completion, rematch intent and first-session usability.
- Keep App IDs and Steamworks credentials out of source. Build/prepare artifacts in CI; SteamPipe upload and public release require human approval.

## Market data handling
Treat third-party sales/revenue estimates as secondary evidence. Record cohort, geography, date window, classification method and survivorship/hit-concentration bias. Never infer a new game's sales from a hit-heavy basket.

## Recheck scope (2026-12-31)
Official docs reviewed: https://partner.steamgames.com/doc/features/playtest ; https://partner.steamgames.com/doc/features/multiplayer/networking ; https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay ; https://partner.steamgames.com/doc/features/remoteplay .

## Not yet verified
No Steamworks partner account, App ID, live lobby, multiplayer session, Steam Playtest app, SteamPipe release or commercial market dataset was audited. This is a platform workflow review, not release certification.


## Fresh platform update — 2 January 2027

Current Steamworks documentation reinforces three separate concerns:

1. **Lobbies** provide discovery, grouping, metadata and invites. They are not the gameplay packet transport.
2. **Networking** must be selected and tested independently (for example Steam Networking Messages/Sockets or an engine/dedicated-server solution).
3. **Steam Playtest** uses an associated child App ID and can gate tester access separately from the main game's review/wishlist flow.

Primary references:
- https://partner.steamgames.com/doc/features/playtest
- https://partner.steamgames.com/doc/features/multiplayer/matchmaking
- https://partner.steamgames.com/doc/features/multiplayer/networking

No Steamworks partner integration, App ID, SteamPipe upload or production publishing is configured in this repository. The next meaningful acceptance test is a small playable prototype with lobby/join, transport, disconnect/reconnect, host-loss, packet-loss and external playtest coverage.
