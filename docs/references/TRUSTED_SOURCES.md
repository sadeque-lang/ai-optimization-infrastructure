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
