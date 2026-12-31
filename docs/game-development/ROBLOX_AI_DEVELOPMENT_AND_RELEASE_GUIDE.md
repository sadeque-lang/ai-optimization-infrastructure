# Roblox game development and deployment with Claude or GPT

**Purpose:** an end-to-end, source-led path from concept to a tested and published Roblox experience. Reviewed 31 December 2026.

## Recommended architecture

- Roblox Studio + Luau for the runtime; keep authoritative gameplay state on the server.
- Claude Code or GPT/Codex as a coding partner, using a game design document, repository instructions, narrow tasks and acceptance tests.
- Roblox Studio's built-in MCP server to let a trusted AI client inspect and modify a development place.
- Git + Rojo for file-first code, reproducible builds and CI. Rojo is community-maintained, not a Roblox product.
- Pinned toolchain: Rojo/Rokit (or Aftman), Wally, Selene, StyLua, Luau LSP, and TestEZ/Lune where appropriate.
- CI: lint/type-check/test/build → review artifact → private/test publish → multiplayer and persistence tests → human-approved production release.

## End-to-end curriculum

### 1. Game design and planning
Write a GDD before implementation: player fantasy, core loop, first-session experience, target devices, controls, progression/economy, save schema, multiplayer model, server authority, asset provenance, performance budget and acceptance criteria. Ask the AI to identify ambiguity and draft milestones; keep creative and product decisions human-owned.

### 2. Studio + AI setup
1. Install Roblox Studio and create a private development experience.
2. Enable Assistant → Manage MCP Servers → Enable Studio as MCP server.
3. Connect Claude Code, Claude Desktop, Codex/ChatGPT desktop or another supported MCP client using the official setup.
4. Give access only to the development place and tools required for the current task.
5. Begin read-only: ask the agent to map the DataModel, script locations and unknowns before editing.

Official setup: [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp), [AI on Roblox](https://create.roblox.com/docs/ai/accelerated-workflows), [official Roblox Studio agent plugin](https://github.com/Roblox/roblox-studio-agent-plugin). Roblox notes that connected MCP clients can read and modify places accessible to Studio; connect only clients you trust.

### 2A. Headless Studio MCP (experimental early access, December 2026)

Roblox announced an Early Access Program for headless Studio on 18 December 2026, with a 25 December update. Headless Studio launches without the UI and exposes the same Studio MCP workflow to an external agent. One process works on one place; parallel agents require separate Studio processes and separate places. This may eventually support more automated build/test workers, but it is not a stable Linux CI runner or a production publishing guarantee.

**Current EAP boundaries to preserve:**
- Windows and macOS only; Linux is not supported in the announced EAP.
- `ChangeHistoryService` undo is disabled in headless mode. Use Git commits and Roblox place versioning as recovery points.
- `TeleportService`, `StudioTestService` and device emulators are unavailable in headless mode.
- Plugin APIs that prompt users return errors; rendering/screenshot paths may be slower without a GPU.
- The user must already be signed in through normal Studio on the same machine/account.
- Do not open the same local place file in desktop Studio and headless Studio at the same time.
- Confirm the exact destination place and permissions before any save/publish operation.

**Recommended experiment:** use a disposable private place, create a clean Git checkpoint, launch one headless Studio process, verify its `studio_id`, run read-only inspection, then a small edit and automated playtest. Capture logs and compare against the desktop Studio workflow. Do not enable unattended production publishing until EAP limitations, rollback and explicit approval are addressed.

Sources: [Headless Studio MCP EAP announcement](https://devforum.roblox.com/t/early-access-program-headless-roblox-studio-mcp/5038555), [Studio MCP documentation](https://create.roblox.com/docs/studio/mcp), [Build with a coding harness](https://create.roblox.com/docs/ai/coding-harness).

### 3. Reproducible source project
Use Git and a Rojo project mapping. A common layout is `src/server`, `src/client`, and `src/shared`. Use strict Luau typing, pinned tools, lockfiles and a documented split between Studio-managed assets and file-managed code/assets. Add `AGENTS.md` and/or `CLAUDE.md` describing architecture, commands, naming, tests, forbidden actions and approval gates.

Official guide: [Rojo on Creator Hub](https://create.roblox.com/docs/projects/rojo).

### 4. Build in vertical slices
Recommended order: boot/player lifecycle/spawn; core mechanic and server state; client input/camera/feedback; UI/accessibility; progression/inventory/economy; persistence and migrations; multiplayer/teleport/reconnect; content/audio/VFX/animation; optimization; analytics/live-ops only when needed.

For each feature, require the AI to inspect current code and official docs, propose a small plan, implement one slice, add tests, run formatting/lint/type/test/build, review its own diff for security and compatibility, and report exact commands and outcomes. Do not accept large untested code dumps.

### 5. Security and persistence (release blockers)
- Treat every client argument as untrusted. Validate type, range, ownership, permissions, current state and rate on the server.
- The server decides currency, inventory, damage, rewards, purchases and progression.
- Never accept arbitrary instance paths, asset IDs or module names from clients and dynamically load or mutate them.
- Make reward/trade/save operations concurrency-safe and idempotent.
- Version saved data; test migrations and recovery.
- Use isolated test data. Roblox warns Studio can access the same DataStores as a live game when API access is enabled.

Official references: [client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), [security tactics](https://create.roblox.com/docs/scripting/security/security-tactics), [remote events](https://create.roblox.com/docs/scripting/events/remote), [DataStores](https://create.roblox.com/docs/cloud-services/data-stores).

### 6. Testing and QA
Automate formatting, lint, Luau type analysis, unit tests, Rojo build, artifact checks, config/schema validation, dependency/license review and secret scanning. In Studio test first join, respawn/death/reconnect, two-client multiplayer, latency/disconnect/teleport failure, DataStore throttling/retries/migrations, mobile/controller UI, exploit attempts against each state-changing remote, and performance on representative low-end devices. A successful build is not proof of live gameplay correctness.

### 7. Deployment and release
**Studio publish** is the best first-publish path and is required for some asset/instance changes. **Open Cloud publishing** can update an existing place from CI after tests. Roblox's API is asynchronous: poll the returned operation ID until completion and verify the resulting version.

Safe stages:
1. Build and archive an immutable place artifact.
2. Publish to a private/test place or save a non-public version.
3. Verify operation completion and version metadata.
4. Run Studio smoke, multiplayer and persistence tests.
5. Review permissions, migrations, rollback and release notes.
6. Require human approval.
7. Publish production; separately change public visibility/audience in Creator Hub when ready.

Roblox documents limitations for EditableImage, EditableMesh, PartOperation, SurfaceAppearance and BaseWrap: publish from Studio after modifying these. See [place publishing usage guide](https://create.roblox.com/docs/cloud/guides/usage-place-publishing) and [create and publish games](https://create.roblox.com/docs/production/publishing/publish-games-and-places). Never place API keys in prompts, source files, logs or artifacts. Use narrowly scoped GitHub Actions secrets; never expose publish credentials to fork PR workflows.

## Videos and talks

### AI-assisted game creation
- [How to Make a Roblox Game With AI — Claude Code full tutorial (SyphoDev, 2026)](https://www.youtube.com/watch?v=afuKhenJldY): Claude Code, skills, Studio MCP, Rojo, assets and end-to-end workflow. Treat third-party cost/tool claims as time-sensitive.
- [How to make a game using AI on Roblox (Roblox Creator Hub)](https://create.roblox.com/docs/videos/how-to-make-a-game-using-ai-on-roblox): official Roblox interview/demo discussing Claude and AI prototyping.
- [Luau Programming Full Course (Codynn, 2026)](https://www.youtube.com/watch?v=9kdRHP-FZCA): language fundamentals, types, tables, functions and control flow.

### Toolchain and release
- [Build with a coding harness (Roblox Creator Hub)](https://create.roblox.com/docs/ai/coding-harness): official guide and walkthrough for Git, Script Sync and Studio MCP.
- [Headless Roblox Studio MCP EAP](https://devforum.roblox.com/t/early-access-program-headless-roblox-studio-mcp/5038555): experimental no-UI Studio mode; use the limitations above.
- [Rojo for Roblox Actually Explained (Distracted Games)](https://www.youtube.com/watch?v=Zhl_NAPMztY): why and how to use file-first workflows.
- [How to use Rojo to easily create Roblox games (MonzterDEV)](https://www.youtube.com/watch?v=18-cGOjfrKw): VS Code, Rojo, Studio plugin and Luau LSP setup.
- [Open Cloud CI/CD workflows — Connect talk](https://www.youtube.com/watch?v=gapG2tH-etI): CI gates and automated publishing concepts; verify current API behavior against official docs.

## GitHub repositories and templates

These are candidate examples, not endorsements or dependencies. Inspect license, activity, dependencies, workflow permissions, scripts, asset rights and secret handling before reuse.
- [Roblox/roblox-studio-agent-plugin](https://github.com/Roblox/roblox-studio-agent-plugin): official Roblox plugin connecting Claude and ChatGPT/Codex to Studio MCP.
- [BlissDirective/Roblox-Game-Design](https://github.com/BlissDirective/Roblox-Game-Design): Claude-led example using strict Luau, Rojo, Wally, Selene, StyLua, TestEZ, GitHub Actions and Open Cloud publishing.
- [rodrigo-guerraa/roblox-hub](https://github.com/rodrigo-guerraa/roblox-hub): Claude Code template, reusable game systems and agent skills.
- [MathisHeriveau/roblox-game](https://github.com/MathisHeriveau/roblox-game): code-first Rojo/Luau foundation with CI, tests and Claude harness.
- [ccollins/roblox-claude-bootstrap](https://github.com/ccollins/roblox-claude-bootstrap): Claude/Cursor bootstrap with Rojo and Studio MCP.
- [atdasu/rojo](https://github.com/atdasu/rojo): Luau/Rojo/Wally/Rokit/Lune template with offline tests and CI.
- [takoyakisoft/roblox-rojo-wally-template](https://github.com/takoyakisoft/roblox-rojo-wally-template): Rojo, Selene, StyLua, Wally and toolchain starter.
- [Be1l-ai/roblox-template](https://github.com/Be1l-ai/roblox-template): harness-neutral agent template; adapt its harness instructions to the selected model.

## Reusable Claude/GPT task prompt

```text
You are the Roblox engineering partner for this repository.
Read the GDD, AGENTS.md/CLAUDE.md, architecture docs and tests first.
Do not edit files yet. Summarize architecture, relevant official Creator Hub
references, unknowns, risks and a small implementation plan.

Implement one vertical slice at a time. Keep gameplay authority on the server,
validate every client-supplied value, use strict Luau types, preserve project
conventions and add tests. Do not invent Roblox API names. Cite official docs
for platform-specific behavior.

Run format, lint, type, test and Rojo build commands. Review the diff for
security, performance, licensing and data-loss risks. Report exact commands
and results. Never publish, change live DataStores, spend money, alter account
permissions or expose credentials. Stop for human approval before production
or irreversible actions.
```

## Release-readiness checklist
- [ ] GDD and acceptance criteria approved.
- [ ] Source tree and tool versions reproducible.
- [ ] Lint, type checks, tests and Rojo build pass.
- [ ] Critical gameplay state is server-authoritative.
- [ ] Remote inputs validated and rate-limited.
- [ ] Persistence migrations/recovery tested on isolated data.
- [ ] Two-client, reconnect, device and performance tests recorded.
- [ ] Third-party code/assets have license and provenance review.
- [ ] Build artifact and release version recorded.
- [ ] Private/test publish verified.
- [ ] Human production-release approval recorded.
- [ ] Rollback plan and post-release smoke test ready.
