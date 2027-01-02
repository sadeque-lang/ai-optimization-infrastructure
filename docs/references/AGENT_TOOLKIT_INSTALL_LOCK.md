# Agent toolkit install lock

**Updated:** 2 January 2027  
**State:** project skills vendored; CLI installers and CI smoke workflow added. User-machine global CLI installation has not been run by this repository commit.

| Component | Exact version / revision | Installation | Current state |
|---|---|---|---|
| OmniRoute | npm `omniroute@3.8.57`; upstream tag `v3.8.57` | Global npm CLI, scripts disabled | Installer + CI smoke test; not connected to any provider or running as a service |
| Ponytail | `v5.4.0`, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356` | Selected skills in `.agents/skills/` | Project-local skills installed; plugin hooks deliberately not enabled |
| Agent Skills | commit `abeb209c43eb9fff62ab078d48c16d8d11d6257c` | Five selected skills in `.agents/skills/` | Project-local skills installed |
| Graphify | PyPI `graphifyy==0.9.140`; upstream tag `v0.9.140`, tag object `656cc0c6a8837ac48b1c87c74dd145ecf89e65da` | `uv tool install graphifyy==0.9.140`; skill in `.agents/skills/` | Installer + CI smoke test; no graph generated |

## Upstream repositories

- OmniRoute: https://github.com/cheaper-inference/OmniRoute
- Ponytail: https://github.com/dietrichgebert/ponytail
- Agent Skills: https://github.com/addyosmani/agent-skills
- Graphify: https://github.com/Graphify-Labs/graphify

## Installation requirements

- Node.js supported by OmniRoute v3.8.57: `>=22.22.2 <23` or `>=24 <27`.
- Python 3.11.5+ supported by Graphify 0.9.140 and `uv`.
- `scripts/install-agent-toolkit.ps1` (Windows) or `scripts/install-agent-toolkit.sh` (macOS/Linux) installs the two CLIs and runs help-only smoke checks.
- The script does not configure provider credentials, enable OmniRoute Radar, start a server, create a graph, or send source files to a model.
- OmniRoute defaults must remain loopback-bound and API-key protected before any remote use. Provider terms and credential permissions must be reviewed before connecting accounts.
- Graphify's AST-only code extraction is local. Semantic extraction of docs/papers/images may use a model and incur token costs; do not run it over the full project without an approved scope and cost estimate.

## Licensing

- OmniRoute: MIT (upstream repository license).
- Ponytail: MIT.
- Agent Skills: MIT.
- Graphify: Apache-2.0 package metadata with bundled MIT notice/license files; preserve both `LICENSE`, `LICENSE-MIT` and `NOTICE` when redistributing the package. The vendored Graphify skill remains under upstream terms; see the upstream repository.
- This file records upstream indications, not legal advice. Recheck exact pinned revision and component licenses before redistribution.
