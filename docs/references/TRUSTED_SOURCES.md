# Trusted source register

**Reviewed:** 2026-12-31

## Trust classes
- **P1 — Primary technical source:** official vendor/platform documentation or maintainer reference. Authoritative for what that publisher documents.
- **P2 — Primary research/data source:** original paper, official dataset page or benchmark protocol.
- **S — Secondary:** independent analysis for context, not a substitute for primary evidence.
- **U — Unverified:** discovered but not claim-checked; do not cite as support.

## Curated primary references

| Domain | Primary source | Class | Intended use | Limitation |
|---|---|---|---|---|
| OpenAI | [API docs](https://developers.openai.com/api/docs) · [Python SDK](https://github.com/openai/openai-python) | P1 | API behavior and SDK usage | Does not prove account model access or this runner's correctness |
| GitHub Actions | [Secure use](https://docs.github.com/en/actions/reference/security/secure-use) · [Dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles) | P1 | Secrets, permissions, action integrity | Repository-specific settings still need inspection |
| Hugging Face | [Jobs guide](https://huggingface.co/docs/huggingface_hub/guides/jobs) | P1 | Job lifecycle, hardware and billing prerequisites | Does not prove a job is running or free for this account |
| vLLM | [Security guide](https://docs.vllm.ai/en/latest/usage/security/) | P1 | Serving deployment security | Does not establish performance on our hardware |
| Roblox | [Client-server runtime](https://create.roblox.com/docs/projects/client-server) · [Security tactics](https://create.roblox.com/docs/scripting/security/security-tactics) · [Data stores](https://create.roblox.com/docs/cloud-services/data-stores) | P1 | Replication, server validation and persistence | Not a game-specific audit |
| Steamworks | [Multiplayer](https://partner.steamgames.com/doc/features/multiplayer) · [Lobbies](https://partner.steamgames.com/doc/features/multiplayer/matchmaking) · [Networking](https://partner.steamgames.com/doc/features/multiplayer/networking) | P1 | Matchmaking and transport design | Does not prove partner access or integration |
| Computer Vision | [COCO dataset](https://cocodataset.org/#home) · [Detection evaluation](https://cocodataset.org/#detection-eval) | P2 | Dataset scope and AP/AR/IoU metrics | Does not prove performance on our camera/gesture workload |
| Roblox Studio automation | [Studio MCP](https://create.roblox.com/docs/studio/mcp) · [Build with a coding harness](https://create.roblox.com/docs/ai/coding-harness) · [Headless Studio EAP](https://devforum.roblox.com/t/early-access-program-headless-roblox-studio-mcp/5038555) | P1 | Official client connection, Script Sync and documented early-access capabilities/limitations | Headless mode is experimental and OS/API-limited; does not prove this repository has a live Studio integration |
| OpenAI Agents SDK | [Python SDK repository](https://github.com/openai/openai-agents-python) · [Tracing](https://openai.github.io/openai-agents-python/tracing/) | P1 | SDK API and trace concepts for a future architecture comparison | MIT license confirmed; not adopted by the current bounded Responses API runner |
| EdgeFirst edge profiling | [Profiler docs](https://doc.edgefirst.ai/latest/profiler/) · [HAL repository](https://github.com/EdgeFirstAI/hal) | P1 | On-target pipeline profiling and Apache-2.0 hardware abstraction code | Vendor product scope; verify device support, profiler distribution license and measurement methodology before adoption |

## Claim verification workflow
1. Write a narrow, falsifiable claim.
2. Open the primary source; record title, publisher, exact URL and retrieval date.
3. Capture the relevant section/table and methodology.
4. Mark the claim supported, partially supported, contradicted or pending. Keep trust class separate from claim status.
5. For benchmarks, record dataset/version/split, model/checkpoint, code, hardware, precision, batch/concurrency, metric implementation and variance where available.
6. Recheck volatile APIs, pricing and model availability before use.
7. Never mark a claim verified solely because a URL exists, a search result mentions it, or its publisher is trusted.

**Important:** the source ledger is a review queue, not a ground-truth dataset. Inherited “verified” labels require claim-level rechecking. Discovery scores are heuristics, not confidence scores or model accuracy.


## Fresh source checks — 2 January 2027

| Source | Class | Scope checked | Limits |
|---|---|---|---|
| OpenAI API model catalogue — https://developers.openai.com/api/docs/models | Primary | Model identifiers and catalogue metadata | Does not prove account access, API key validity or runner success |
| Roblox Studio MCP — https://create.roblox.com/docs/studio/mcp | Primary | Built-in local MCP, supported interaction model and trust boundary | Studio actions depend on connected user/place permissions; no project integration claimed |
| Roblox AI workflows — https://create.roblox.com/docs/ai/accelerated-workflows | Primary | Current AI-assisted Studio workflow | Feature availability may vary; not proof of local use |
| Roblox Assistant — https://create.roblox.com/docs/assistant/guide | Primary | DataModel, scripts, assets, materials, meshes and assistant capabilities | Generated assets/code require review |
| Roblox server authority — https://create.roblox.com/docs/projects/server-authority | Primary | Server-authoritative state and client prediction | Not evidence of template runtime tests |
| Roblox client/server boundary — https://create.roblox.com/docs/scripting/security/client-server-boundary | Primary | Validation of client-originated inputs | Not proof a game implementation is secure |
| Steam Playtest — https://partner.steamgames.com/doc/features/playtest | Primary | Child App ID and gated testing model | No partner account or Playtest app configured |
| Steam matchmaking/lobbies — https://partner.steamgames.com/doc/features/multiplayer/matchmaking | Primary | Lobby discovery/grouping | Lobby API is not gameplay packet transport |
| Steam Networking — https://partner.steamgames.com/doc/features/multiplayer/networking | Primary | Current networking API families | No target-game integration or network benchmark |
| Qualcomm Jester — https://www.qualcomm.com/developer/software/jester-dataset | Primary | Dataset size/classes and research-use agreement | Research license; obtain/inspect agreement before use |
| EgoHands derivative — https://universe.roboflow.com/brad-dwyer/egohands-public | Secondary hosting/license listing | Roboflow-hosted derivative listing says CC BY 4.0 | Verify exact version and original-source rights before redistribution |


## Agent and inference tooling source review — 2 January 2027

| Source | Class | Scope checked | Limits |
|---|---|---|---|
| [OmniRoute repository](https://github.com/cheaper-inference/OmniRoute) · [security policy](https://github.com/cheaper-inference/OmniRoute/blob/main/SECURITY.md) · [auth posture](https://github.com/cheaper-inference/OmniRoute/blob/main/docs/security/INFERENCE_AUTH_POSTURE.md) | P1 maintainer source | OpenAI-compatible gateway, routing, provider integrations, auth/security documentation and MIT license indication | Maintainer claims do not establish our security posture, provider availability, current quotas, privacy suitability or cost/quality gains. Review exact release before installation. |
| [Ponytail repository](https://github.com/dietrichgebert/ponytail) · [benchmark report](https://github.com/dietrichgebert/ponytail/blob/main/benchmarks/results/2026-10-07-agentic.md) | P1 maintainer source | Simplification, whole-repository review, audit and isolated task-to-PR workflow; MIT license indication | Published benchmark numbers are maintainer-reported for their setup and are not results for this project. |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | P1 maintainer source | Skill workflows for spec, planning, incremental implementation, TDD, source-driven development and review; MIT license indication | Host compatibility varies; inspect exact skills/scripts and pin revision before installing. |
| [Graphify repository](https://github.com/Graphify-Labs/graphify) | P1 maintainer source | Local AST/code graph, documentation ingestion, graph query/update and edge provenance labels; repository reports Apache-2.0 and MIT license files | Verify exact release/component licenses; inferred edges and model-assisted extraction are not ground truth; token claims are corpus-specific. |
