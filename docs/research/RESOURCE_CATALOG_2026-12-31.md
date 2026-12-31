# Curated research resource catalog — 31 December 2026

**Scope:** new videos, articles and repositories added to the Workflow portal on 31 December 2026.  
**Source of truth:** [source verification ledger](../../data/research/source_verification_ledger.csv), records 50–68.  
**Review rule:** source existence/metadata is verified separately from the truth of any technical or performance claim.

## Roblox development

| Type | Resource | Publisher / date | Source class | What it helps with | Limitations |
|---|---|---|---|---|---|
| Video | [How to make a game using AI on Roblox](https://create.roblox.com/docs/videos/how-to-make-a-game-using-ai-on-roblox) | Roblox Creators · 11 Jun 2026 | Official | AI-assisted prototyping, Studio MCP and iterative playtesting. | Tutorial evidence, not proof of this repo's integration. |
| Video | [How to start coding with AI on Roblox (MCP)](https://create.roblox.com/docs/videos/how-to-start-coding-with-ai-on-roblox-mcp) | Roblox Creators · 11 Jun 2026 | Official | Editor, Git, Script Sync and MCP setup. | Prefer written docs for exact API names; captions may be imperfect. |
| Video | [Claude Code Roblox full tutorial](https://www.youtube.com/watch?v=afuKhenJldY) | SyphoDev · 4 Oct 2026 | Community | Claude skills, Studio MCP, asset creation and Open Cloud workflow. | Audit all third-party tools, scopes and asset licenses. |
| Video | [Roblox AI full course](https://www.youtube.com/watch?v=z6HJrng9Zr4) | fwjelaa · 2 Nov 2026 | Community | Long-form setup, maps, models, UI, animation and VFX path. | Contains community skills and third-party/sponsored material. |
| Video | [Roblox AI full tutorial](https://www.youtube.com/watch?v=ljxjPBWo71U) | StackdAI · 10 Dec 2026 | Community | Beginner walkthrough from prompt to Studio MCP, prototype and publish. | Short tutorial; verify monetization and publishing against official policy. |
| Article | [Use Open Cloud with Studio MCP](https://create.roblox.com/docs/studio/mcp-open-cloud) | Roblox Creator Hub · checked 31 Dec 2026 | Official | Per-game Open Cloud scopes and Studio-mediated credentials. | Does not mean this project has a live publish integration. |
| Repository | [Roblox Studio Agent Plugin](https://github.com/Roblox/roblox-studio-agent-plugin) | Roblox Corporation · MIT · updated 31 Dec 2026 | Official | Connects Claude and ChatGPT/Codex clients to Studio's built-in MCP server. | Local Studio access can edit places; connect only trusted clients and scope permissions. |
| Repository | [roblox-hub](https://github.com/rodrigo-guerraa/roblox-hub) | Community · MIT · updated 30 Dec 2026 | Community | Rojo template, pinned toolchain, reusable game systems and agent skills. | Audit code, dependencies, server authority and licensing before reuse. |
| Repository | [BloxForge](https://github.com/princeofscale/bloxforge) | Community · MIT · updated 6 Nov 2026 | Community | Local Studio MCP bridge for inspection, edits, playtests and debugging. | Review localhost exposure, tool permissions and destructive operations. |

## Agent workflows, coding and evaluation

| Type | Resource | Publisher / date | Source class | What it helps with | Limitations |
|---|---|---|---|---|---|
| Article | [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) | OpenAI Developers · current docs checked 31 Dec 2026 | Official | Turn trace failures into repeatable tests and compare behavior across changes. | Does not prove this repo's runner correctness. |
| Article | [Claude Code hooks reference](https://code.claude.com/docs/en/hooks) | Anthropic · current docs checked 31 Dec 2026 | Official | Hook lifecycle, matchers, command/HTTP/MCP handlers and schemas. | Hook safety depends on local implementation and permissions. |
| Video | [Langfuse tracing, evals and experiments walkthrough](https://www.youtube.com/watch?v=THfB4p2xCFY) | Langfuse · 18 Sep 2026 | Vendor demo | Traces, eval datasets, dashboards, CI experiments and prompt management. | Product demonstration; validate privacy and operational overhead. |
| Video | [Why AI agents fail in production](https://www.youtube.com/watch?v=wPdoZRbvaF4) | Google Cloud Tech · 30 Sep 2026 | Vendor tutorial | Trace standardization, deterministic checks, rubrics and cost/latency measurement. | Example integrations are vendor-specific. |
| Article | [Deep Agents vs LangChain vs LangGraph](https://www.langchain.com/blog/deep-agents-vs-langchain-vs-langgraph) | LangChain · 6 Aug 2026 | Maintainer article | Distinguishes runtime, framework and harness abstraction levels. | Vendor-authored comparison; validate operational fit. |

## Inference and Computer Vision

| Type | Resource | Publisher / date | Source class | What it helps with | Limitations |
|---|---|---|---|---|---|
| Article | [Serving agentic workloads with vLLM and Mooncake](https://vllm.ai/blog/2026-05-06-mooncake-store) | vLLM · 6 May 2026 | Maintainer engineering report | Shared-prefix reuse and distributed KV-cache architecture for agent workloads. | Reported performance is workload/hardware-specific, not an independent guarantee. |
| Article | [YOLO26 architecture and edge deployment](https://www.ultralytics.com/blog/ultralytics-yolo26-the-new-standard-for-edge-first-vision-ai) | Ultralytics · 2026 | Vendor article | Model family, edge formats and deployment workflows. | Reproduce benchmark claims on target hardware; inspect licensing. |
| Video | [Ultralytics Platform deployment](https://www.youtube.com/watch?v=JjgQYPetX8w) | Ultralytics · 18 Mar 2026 | Vendor tutorial | Prediction, export, endpoint deployment and monitoring. | Platform-specific. |
| Video | [YOLO26 TensorRT batch inference](https://www.youtube.com/watch?v=VHGfpOrPh-s) | Ultralytics · 27 Mar 2026 | Vendor benchmark demo | Demonstrates batch inference and TensorRT FP16 on DGX Spark. | Vendor-reported, hardware-specific; do not transfer FPS claims to another device. |
| Repository | [Ultralytics](https://github.com/ultralytics/ultralytics) | Ultralytics · AGPL-3.0 · updated 31 Dec 2026 | Maintainer repository | YOLO models for detection, segmentation, pose, classification and tracking. | Repository AGPL-3.0; model weights may have separate terms. Review commercial obligations. |

## Selection guidance

- **Roblox:** begin with official Creator Hub documentation and the official plugin. Community toolkits are optional accelerators and must pass local security, license and game-architecture review.
- **Agent evaluation:** start with trace-derived failure cases and deterministic outcome checks. Use model-based graders as supporting signals, not the only release gate.
- **Inference:** compare vLLM/SGLang under the actual prompt length, concurrency, model and hardware; do not transfer published speedups directly.
- **Computer Vision:** choose the task and dataset before choosing a model. Record accuracy and end-to-end latency/memory on the target hardware. The project currently has no measured CV baseline.
- **Licensing:** MIT and AGPL repository licenses are not interchangeable. Inspect repository license, model-weight terms, asset licenses and intended distribution model separately.

## Ledger update

Records 50–68 were appended to `data/research/source_verification_ledger.csv`; source records remain marked as not verified against any stronger technical claim. The trusted source registry was also extended with trust class, claim scope and limitations. These additions do not change candidate trust or imply implementation.


## Additional OpenAI documentation — records 69–71

- [Agents SDK guide](https://developers.openai.com/api/docs/guides/agents/sdk): current code-first SDK documentation; does not imply repository adoption.
- [Agents API tracing guide](https://developers.openai.com/api/docs/guides/agents-api/tracing): session and trace structure for model/tool execution; not proof of project deployment.
- [AgentKit lifecycle notice](https://openai.com/index/introducing-agentkit/): the official page's 2026-06-03 update states Agent Builder and Evals wind down from 2026-11-30, recommending the Agents SDK for workflows continuing as code. Avoid starting new code-first work on retired Agent Builder/Evals.

These official documentation/lifecycle records are added to the source ledger as IDs 69–71 and are not implementation claims.
