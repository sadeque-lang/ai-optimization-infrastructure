# Godot multiplayer starter — disposable runtime evaluation

**Status:** candidate runtime smoke passed on Linux; Windows acceptance and project adoption remain pending.

## Candidate

- Repository: https://github.com/CodingQuests/godot-multiplayer-starter
- Tested source commit: `ccde74b9490cdd8ff5856dc83eba4ff65dd7b380`
- License: MIT (verified in the candidate's LICENSE file).
- Candidate README states Godot 4.7 or later and reports testing on Godot 4.7.2 on Windows. It includes a dedicated server, host/join, a scripted `--bot` client, an F3 network inspector, an F4 application-message lag dial, and a Python UDP impairment proxy.
- Runtime used here: official Godot 4.8 stable, Linux x86_64. This is a compatibility smoke, not a Windows test or a claim that the candidate has been independently certified on 4.8.

## Results

| Check | Result | Evidence |
|---|---|---|
| Import / editor scan | PASS | `godot --headless --editor --path . --quit` exited 0; scripts/classes and project files scanned. |
| Dedicated server startup | PASS | Server listened on UDP 7654 and reported authority peer 1. |
| Client registration | PASS | Instrumented server received two registration RPCs; both clients received roster snapshots. |
| Two-client ready / round start | PASS with test harness adaptation | Two bot clients registered; both became ready; server reported `peers=2`, `can_start=true`, `world_ready=3`, then started the round. |
| Impaired UDP client | PASS with test harness adaptation | One client connected through `udp_proxy.py` configured for 80 ms one-way delay, ±20 ms jitter and 2% datagram loss. Proxy counters showed bidirectional payload and dropped datagrams. |
| Process stability | PASS for smoke duration | Server and both clients ran for the 9-second observation window without logged errors/crashes. |

## Test harness caveat

The original project was first imported unmodified. For observable network evidence, a disposable copy was instrumented with print statements in `Net.gd` and `SessionFlow.gd`. The two-bot scenario also added a test-only gate so each bot waited until two peers were registered before setting ready; without this, the first bot can legitimately start a dedicated-server round before the second client joins. The candidate's game source in GitHub was not modified, and nothing was copied into this repository.

The direct client+bot smoke also showed two successful client registrations. The proxy scenario verifies real UDP datagrams traversed the impairment relay; it does not prove gameplay quality under all network conditions.

## What remains unverified

- Windows Godot 4.7.2 execution, matching the candidate's stated tested platform/version.
- Manual two-window UI interaction and visual correctness.
- Repeated soak tests, reconnect/disconnect, host loss, full 4-player capacity, NAT/Internet behavior, packet-loss sweeps and latency percentiles.
- Integration into a project-specific game; this candidate is still an external reference, not a vendored dependency or approved production foundation.

## Next actions

1. Keep this candidate isolated until Windows acceptance is completed.
2. On Windows, import with Godot 4.7.2 stable, run host + client, then dedicated server + bot.
3. Repeat with the proxy at 80 ms/±20 ms/2% loss and harsher 150 ms/±40 ms/5% loss; capture round-trip, prediction correction, reconnect and error logs.
4. Review server-authority and RPC validation before reusing any gameplay code. The candidate README itself documents limitations (four players, no host migration, no lobby browser/relay/NAT traversal, and no chat rate limit).

## References

- Candidate source and README: https://github.com/CodingQuests/godot-multiplayer-starter
- Godot 4.8 stable download: https://godotengine.org/download/linux/
- Godot 4.7.2 archive: https://godotengine.org/download/archive/4.7.2-stable/


## Reproducible CI smoke

The repository now includes `tools/godot_candidate_smoke.py` and `.github/workflows/godot-multiplayer-smoke.yml`. The script downloads official Godot 4.8 stable, fetches the pinned upstream commit, creates an instrumented temporary copy, runs the same dedicated-server/two-bot/UDP-proxy smoke, asserts the registration/readiness/round/traffic evidence, and cleans up. It was run locally without a preinstalled binary and passed all seven assertions. The workflow runs on changes to this harness/evaluation or by manual dispatch. It uses no secrets and has read-only repository permissions.
