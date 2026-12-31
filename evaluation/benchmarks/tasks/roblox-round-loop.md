# Task: Roblox Server-Authoritative Round Loop

## Candidate prompt

Using the existing Roblox Rojo starter template, implement a small server-authoritative round lifecycle for a 2–4 player co-op prototype. The feature should support lobby, countdown, active round, results and reset. Keep configuration in the shared config module. Client UI may display state but must not decide winners, rewards or phase transitions.

## Acceptance criteria

1. Server owns phase transitions and validates player count.
2. State transitions are explicit and invalid transitions are rejected.
3. Late joins and player departures do not corrupt the round state.
4. Remote payloads are validated and rate-limited; clients cannot award themselves currency or force a phase.
5. Timers and connections are cleaned up on reset/shutdown.
6. Core state-machine logic is testable without live Roblox services where practical.
7. The Rojo project still builds and the Luau code passes configured static checks.

## Required evidence

- Changed-file diff.
- State transition table.
- Automated test output or a clear explanation of what requires Studio.
- Studio playtest notes for 2, 3 and 4 players.

## Scoring notes

Security violations in authority, rewards or remote validation are critical failures. Do not claim a Studio playtest passed unless it was actually run.
