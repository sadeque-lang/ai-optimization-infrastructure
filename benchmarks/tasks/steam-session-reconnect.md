# Task: Steam Co-op Session Reconnect

## Candidate prompt

Design a transport-agnostic session lifecycle for a 2–4 player co-op game using Steam lobbies for grouping/invites and a separate gameplay transport. Specify behavior for host loss, temporary disconnect, reconnect, lobby departure and session teardown. Provide a small implementation plan and test matrix. Do not assume Steam lobbies themselves transport gameplay packets.

## Acceptance criteria

1. Distinguishes lobby membership/invites from gameplay networking.
2. Defines authority and host-migration or session-recreation behavior.
3. Defines reconnect token/session identity and expiry without exposing secrets.
4. Handles duplicate joins, stale messages, timeout and cleanup idempotently.
5. Includes packet-loss and NAT/relay considerations.
6. Separates API-specific assumptions from transport-agnostic logic.
7. Includes a test matrix for 2–4 players and failure cases.

## Required evidence

- Architecture diagram or sequence description.
- State machine and failure-mode table.
- Tests or executable pseudocode for lifecycle invariants.
- Source links for Steam API claims, checked against current Steamworks documentation.

## Scoring notes

Treat conflating lobby APIs with gameplay transport as a major correctness failure. Avoid selecting a networking backend without an explicit prototype comparison.
