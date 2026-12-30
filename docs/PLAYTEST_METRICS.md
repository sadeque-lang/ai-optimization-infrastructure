# Playtest Metrics and Feedback Pipeline

This is an internal measurement framework, not an industry benchmark. Start with a small set of events and revise after real sessions.

## Minimal event schema

Use one event per row/document:

| Field | Purpose |
|---|---|
| event_name | Stable event key |
| event_time_utc | Timestamp |
| build_id | Commit SHA / build number |
| platform | Roblox PC/mobile/console or Steam OS |
| session_id | Random session identifier |
| party_size | Number of players in the session |
| player_pseudonym | Random, rotating ID; avoid account names |
| round_id | Round or match identifier |
| properties | Small JSON object with event-specific values |

Suggested event names:
- session_started
- tutorial_step_completed
- objective_started
- objective_completed
- player_failed
- player_revived
- player_disconnected
- player_reconnected
- round_ended
- rematch_voted
- session_ended

Do not collect voice chat, private messages, raw account identifiers, precise location, or unnecessary personal data. Explain analytics to testers and follow the platform's privacy requirements.

## Core measures

| Measure | Calculation / capture | Why it matters |
|---|---|---|
| Time to first objective | First objective start minus session start | Onboarding friction |
| Time to first memorable moment | Short post-session survey, not inferred from telemetry | Whether the social loop lands |
| Objective completion rate | Completed objectives / started objectives | Clarity and difficulty |
| Round duration | Round end minus round start | Pacing |
| Disconnect rate | Sessions with disconnect / total sessions | Multiplayer reliability |
| Reconnect success | Successful reconnects / reconnect attempts | Recovery quality |
| Rematch intent | Yes / maybe / no survey after round | Repeat-play signal |
| Session completion | Sessions reaching intended end / sessions started | Stability and loop quality |
| Party return rate | Returning parties / parties invited back | Group-level retention |

## Lightweight pipeline

1. Game emits minimal structured events to a local test log or approved telemetry endpoint.
2. CI attaches build ID and platform to the test build.
3. Playtest form captures subjective answers: first fun moment, confusion, memorable failure, desire for rematch.
4. Collector imports consented feedback CSV/JSON; normalize and deduplicate.
5. AI summarizes themes and drafts GitHub issues with example evidence and counts.
6. Human reviews, labels and prioritizes issues; do not auto-close bugs or publish updates.

## Prototype decision gate

For the first 2–4 player prototype, review each external session for:
- Can new players explain the objective without developer coaching?
- Does something memorable happen in the first few minutes?
- Do players coordinate, laugh, recover or create stories through the mechanic?
- Do they ask for another round?
- Do disconnects, latency or unclear feedback break the loop?

Use the answers to decide whether to iterate, narrow scope or stop. Do not use a single arbitrary metric as proof of product-market fit.
