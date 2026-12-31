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
