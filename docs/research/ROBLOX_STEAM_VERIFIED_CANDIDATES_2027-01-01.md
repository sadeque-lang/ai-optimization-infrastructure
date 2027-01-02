# Roblox and Steam candidate verification — 1 January 2027

## Scope and method

This is an initial source-level review of ten repositories discovered by the Roblox/Steam topic collector. On 2027-01-01, the review checked GitHub repository metadata, each default-branch README, available license files, and the latest-release endpoint where one existed.

**This is not a security audit or a production-readiness assessment.** No repository was cloned, installed, built, executed, benchmarked, or connected to Roblox Studio or Steam. README performance, security, local-only, and feature claims remain publisher claims unless separately reproduced. A missing GitHub license field is treated as “no license detected,” not as a legal conclusion.

## Shortlist

| Repository | Verified source facts | License / release | Assessment |
|---|---|---|---|
| [RoDev Architect](https://github.com/natsuki55878/rodev-architect) | README describes a Codex skill for Roblox architecture, Luau, debugging, UI, networking/security, performance reviews and testing. Studio/Rustudio integrations are optional; the skill says to use only tools actually available. | MIT; no GitHub release found. | **High-priority workflow candidate.** Review the skill files and scripts before adding it to the project’s Codex roles. |
| [Renium](https://github.com/Superwheat/renium) | README describes two-way Roblox Studio sync, Git integration and MCP automation. Its headline speed/token-efficiency comparisons are self-reported; the cited timings refer to older versions and have not been reproduced here. | AGPL-3.0; latest release endpoint returned v0.8.1 (2026-12-31). | **High technical relevance, licensing gate.** Benchmark in an isolated Roblox place; obtain AGPL compatibility review before adoption. |
| [Friendslop Template](https://github.com/RGonzalezTech/Friendslop-Template) | README describes a Godot 4.8 starter with ENet, synchronized scenes, lobby/player spawning, input routing and GUT tests. It explicitly frames itself as a personal-use starter for future friendslop projects. No Steamworks integration is described in the README. | MIT; v0.3.0 (2026-12-13). | **Best immediate co-op foundation candidate.** Inspect scene replication and tests; add Steam integration separately rather than assuming it is included. |
| [How to Zombie](https://github.com/kylescudder/how-to-zombie) | README describes a 1–4 player Godot 4.7 co-op shooter using GodotSteam for Steam lobbies, invites and P2P networking, with a LAN/IP mode. README says the human squad playtest estimate still needs validation. | MIT; no GitHub release found. | **Useful GodotSteam architecture reference.** Read networking and lobby code before reuse; no build or playtest run. |
| [steamship](https://github.com/Aureliolo/steamship) | README describes a Rust CLI and MCP server around Valve steamcmd, app/depot script validation, dry-run upload checks and CI use. README/release docs advertise signed releases, SBOM and SLSA Build 3; those supply-chain claims were not independently verified in this review. | MIT OR Apache-2.0; v1.5.0 (2026-12-31). | **High-priority Steam deployment candidate.** Audit release artifacts and credential handling before integration. No Steam login or upload was attempted. |
| [MERIDIAN Roblox game](https://github.com/dwijjoshi14/roblox-game) | README describes a story-driven Rojo/Luau game with menu, opening cutscene, trial gameplay/audio, design docs, pure-Luau tests and a Studio playtest build. | GitHub metadata did not detect a license; no release found. | **Useful project-structure reference only.** Do not copy code/assets without license clarification. |
| [Roblox Project Foundation](https://github.com/felixscd/Roblox-Project-Foundation) | Repository description calls it a default Roblox project template; metadata showed 68 stars and no detected license. This review did not inspect its full file tree or test it. | No license detected. | **Low-confidence template lead.** Clarify license and inspect contents before use. |
| [StudioForge AI](https://github.com/StudioForge-Team/StudioForge-ai) | README describes a local-first Roblox Studio game-making app and states current downloads are keyless. The README badge says 0.1.42 while the latest-release endpoint returned the studioforge tag named 0.1.41; the version mismatch needs clarification. | Proprietary, all rights reserved; latest release named 0.1.41 (2026-11-23). | **Product evaluation only.** No code or assets may be reused under the published license. Local-only/security statements are not audited. |
| [ZeroDev](https://github.com/alihsgsy272828xh/ZeroDev) | README says the application source is not published here, sign-in requires membership in its Discord server, and the app can use provider sessions or API keys. README documents unsigned Windows builds and ad-hoc-signed/not-notarized macOS builds. | Proprietary; v1.3.0 (2026-12-31). | **Do not integrate as source.** Treat as an external product; security, distribution and account requirements need separate review. |
| [Alien: Isolation Co-op](https://github.com/Lannom-Studios/alien-isolation-coop) | README explicitly labels the mod early alpha, says the campaign was checked with two game copies on one PC but few two-person sessions have been run, and recommends a telemetry-enabled edition to help find bugs. | GitHub metadata returned NOASSERTION; build-47 (2026-12-31). | **Research reference only.** No license detected; telemetry and installer behavior need review before any use. |

## Recommended next steps

1. Evaluate RoDev Architect as a Codex skill candidate in a disposable test project; keep its optional Studio/Rustudio integrations disabled unless explicitly configured.
2. Benchmark Renium against the existing Rojo workflow on a non-production place. Record exact versions, hardware, instance counts, memory, sync times and AI-token methodology. Do not repeat its README efficiency claims as project results.
3. Use Friendslop Template as the first Godot networking code-review target; inspect ENet scene replication, disconnect handling and tests. Compare with How to Zombie’s GodotSteam P2P implementation.
4. Audit steamship’s v1.5.0 release provenance and credential path. Only then design a dry-run Steam upload workflow using a dedicated test app/depot and user-managed secrets.
5. Keep StudioForge and ZeroDev as external product comparisons, not dependencies. Do not copy proprietary code or assets.
6. Resolve license status before reusing any code from MERIDIAN, Roblox Project Foundation or Alien: Isolation Co-op.

## Evidence boundary

All ten rows are source-level checks only. None is marked as a tested integration, adopted dependency, safe-to-run binary, or verified production workflow. See the [source verification ledger](../../data/research/source_verification_ledger.csv) for per-repository records.


## Follow-up candidate refresh — 2 January 2027

This is a separate source-level follow-up, not a rerun of the GitHub topic collector. Four additional repositories were checked against the GitHub repository API, default-branch README and latest-release endpoint where available. The repository API supplied the license field; release tags/dates are GitHub release metadata. No repository was cloned, installed, executed, benchmarked, or connected to Studio/Steam.

| Repository | Verified facts | License / release | Assessment |
|---|---|---|---|
| [BloxForge](https://github.com/princeofscale/bloxforge) | README describes a local MCP bridge for Roblox Studio covering Luau inspection/editing, world construction, playtests, debugging, Rojo/Rokit/Wally orchestration, scoped capabilities, confirmation gates, dry runs and rollback. GitHub reports 9 stars, default branch `main`, last push 2026-10-15. | MIT; latest release v4.4.0 published 2026-09-01. | **High-priority isolated evaluation.** Promising capability model, but release/push freshness gap and low adoption mean inspect source, dependencies, network binding and permission boundaries before trial. |
| [Godot Multiplayer Starter](https://github.com/CodingQuests/godot-multiplayer-starter) | README documents server-authoritative ENet co-op, host/client/dedicated-server modes, client prediction/reconciliation, validated RPCs, bot client, network inspector and lag/loss simulation. README reports testing on Godot 4.7.2 stable with host/client on one machine and headless dedicated server. GitHub reports 74 stars; last push 2026-10-09. | MIT; v1.0.0 published 2026-10-03. | **High-priority co-op test harness candidate.** Its test tooling makes it a stronger first review target than a template with no stated fault-injection tools. README test claims remain publisher claims until reproduced. |
| [Roblox Studio Agent Plugin](https://github.com/Roblox/roblox-studio-agent-plugin) | Official Roblox repository. README describes setup for Claude and ChatGPT desktop/Codex, connecting to Studio's built-in MCP server. It warns that agents can modify places and recommends saving a version before larger changes. GitHub reports 166 stars; last push 2026-12-18. | MIT; no GitHub release found. | **Preferred first Roblox integration path.** Official source and native Studio MCP reduce third-party bridge dependency. Use a disposable development place and review every mutation. |
| [game-ci/steam-deploy](https://github.com/game-ci/steam-deploy) | README describes a GitHub Action wrapper around `game-ci/cli deploy steam`, invoking Valve SteamCMD on the runner. Requires Steam partner access and a dedicated build account; supports Config VDF or username/password/TOTP. GitHub reports 353 stars; last push 2026-12-21. | MIT; v3.3.2 published 2026-12-01. | **Deployment workflow reference, gated.** Do not add secrets or publish until there is a Steam partner account, dedicated least-privilege build account, App ID and test branch. Pin a reviewed version/commit. |

### Priority changes

1. Test the official Roblox Studio Agent Plugin in a disposable place before evaluating third-party bridges. It is the official integration and directly documents the Windows/Codex setup path.
2. Keep BloxForge as a comparison candidate, not an adopted tool. Its README's safety features are not a security audit, and release freshness needs review.
3. Use Godot Multiplayer Starter as the first multiplayer code-review/validation target. Reproduce its two-client and dedicated-server tests before comparing Friendslop Template or GodotSteam-specific projects.
4. Keep game-ci/steam-deploy as a deployment design reference only. No Steam credentials, App ID, or upload were used.

All four remain research candidates, not project dependencies or verified integrations. See the source verification ledger for dates and evidence boundaries.


## Second-wave candidate review — 2 January 2027

The fresh collector snapshot produced additional candidates. Five high-signal leads received a GitHub repository API, README, license-field and release check. These checks are still source-level only; no repository was cloned, installed, executed, or benchmarked.

| Repository | Verified facts | License / release | Assessment |
|---|---|---|---|
| [studstax](https://github.com/jino27/studstax) | README describes a Claude Code plugin for Roblox development with clarification before edits, small checked steps, remembered project preferences, and safety prompts. It reports early v0.3.0 and explicitly says most real sessions were on Haiku and mostly without Roblox Studio; it cannot yet show superiority over plain Claude Code. | MIT; no GitHub release found. Last push 2027-01-02. | **Promising workflow design, not a validated integration.** Review skill instructions and hooks; do not infer Studio playtest support from README. |
| [Roblue](https://github.com/artzeeker/roblue) | README describes a Windows 10/11 desktop studio with ACP agents, own API keys, Rojo, Studio MCP, Git/GitHub and 3D asset tooling. It advertises installer and portable Windows packages. GitHub reports no license field; latest release v0.3.3 published 2027-01-02. | No license detected; v0.3.3. | **External product evaluation only.** No source reuse until a license is added/clarified. Review installer provenance, auto-update, secret storage, agent permissions and telemetry before running. |
| [Godot Online & WebRTC Voice Chat](https://github.com/GRieck2/godot-online-and-voice-chat) | README describes Steam lobbies/P2P, ENet fallback, WebRTC audio processing and Opus spatial voice. It bundles GodotSteam and TwoVoIP GDExtensions and lists Windows/Linux/macOS binaries. | MIT; v1.0.0 published 2026-12-20. | **Potential co-op feature reference, with dependency gate.** Audit bundled native binaries, upstream licenses, platform compatibility and voice-data handling before installation or redistribution. |
| [Edgegap GodotSteam dedicated-server sample](https://github.com/edgegap/server-sample-godotsteam-dedicated-server) | README describes a headless GodotSteam server, ENet client connection, Steam auth-ticket validation and Edgegap deployment. It documents test dates in November/December 2026, including a Windows client ticket-auth flow. | MIT; no GitHub release found. | **High-value dedicated-server reference.** Author-reported tests are not independently reproduced. Review API token scope, short-lived registry credentials, container image and deployment cleanup before use. |
| [Godot Multiplayer Starter](https://github.com/CodingQuests/godot-multiplayer-starter) | Previously reviewed in this report; server-authoritative ENet, validated RPCs, bot client and lag/loss test harness. | MIT; v1.0.0. | **First co-op runtime-validation target.** Keep this ahead of more complex Steam integrations for the first local test. |

### Second-wave decision

- First local test target: Godot Multiplayer Starter, because its bot and impairment tools support repeatable network testing without Steam credentials.
- First Roblox workflow target: Roblox's official Studio Agent Plugin; studstax is a Claude-specific comparison and Roblue remains unlicensed external software.
- Dedicated-server reference: Edgegap sample, not a production deployment template until its secrets and lifecycle are reviewed.
- Voice-chat candidate: defer until privacy, native dependency and redistribution review is complete.

All remain candidates. No dependencies were added to this repository.
