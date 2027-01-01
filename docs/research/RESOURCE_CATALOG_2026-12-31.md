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


## December 2026 research refresh — records 72–82

**Checked:** 31 December 2026. These additions are deduplicated against the existing 71 records. Source existence/metadata and license metadata are checked separately from technical claims and benchmark reproducibility.

### Videos

| Resource | Publisher / date | Source class | What it helps with | Limitations |
|---|---|---|---|---|
| [Real-World Edge AI: Profiling Vision Models Directly on Target Hardware](https://www.youtube.com/watch?v=NRIDIJes-4o) | The IoT Show · 1 Dec 2026 | Industry interview / partner demo | EdgeFirst Profiler, end-to-end capture/preprocess/inference/postprocess timing, Perfetto and Parquet traces. | Demonstration uses a named Raspberry Pi 5 + Hailo-8L setup; do not transfer its power/FPS claims to other hardware. |
| [Why AI agent prototypes fail in production (and how Agents CLI fixes it)](https://www.youtube.com/watch?v=sxV65DC2gdY) | Google Cloud Tech · 15 Dec 2026 | Vendor tutorial | Production deployment, identity, traces, framework extensions, pre-deploy security and regression evals. | Google Cloud-specific workflow; reported internal benchmark improvements are not independently reproduced. |
| [OpenAI Agents SDK Course for Beginners](https://www.youtube.com/watch?v=fEnS1GQYaXM) | Yash Jain · 18 Oct 2026 | Community tutorial | Python Agents SDK, tools, handoffs, guardrails, sessions, MCP, tracing and tests. | Community content; use official versioned docs for exact API behavior. |
| [Build a Roblox pet collector simulator with Claude and Higgsfield](https://www.youtube.com/watch?v=fDZ8GX4aGzc) | Sanji Nai-Chien · 10 Dec 2026 | Community build | A creator's end-to-end collector-simulator build using Claude and Studio MCP. | Creator-reported results, including monetization, are not independently verified; audit generated assets and publishing permissions. |

### Articles and official documentation

| Resource | Publisher / date | Source class | What it helps with | Limitations |
|---|---|---|---|---|
| [Headless Roblox Studio MCP — Early Access announcement](https://devforum.roblox.com/t/early-access-program-headless-roblox-studio-mcp/5038555) | Roblox Developer Forum · 18 Dec 2026; update 25 Dec | Official early access | Headless Studio processes, MCP automation and parallel isolated Studio instances. | Experimental EAP, Windows/macOS only; Linux, undo, TeleportService, StudioTestService and DeviceEmulators are unsupported. Not a production CI guarantee. |
| [Build with a coding harness: Script Sync + MCP](https://create.roblox.com/docs/ai/coding-harness) | Roblox Creator Hub · checked 31 Dec 2026 | Official | Connect an AI-enabled editor, Git, Script Sync and Studio MCP for agent-assisted editing and playtesting. | Studio MCP can edit places accessible to the signed-in account; use private places and least privilege. |
| [Run Ultralytics YOLO on Raspberry Pi with OpenVINO](https://www.raspberrypi.com/news/run-ultralytics-yolo-on-raspberry-pi-with-openvino/) | Raspberry Pi with Intel/Ultralytics contributors · 15 Jul 2026 | Engineering tutorial | OpenVINO setup, model export, target compilation, caching and repeatable edge packaging. | Raspberry Pi and OpenVINO-specific; benchmark claims need reproduction on the actual target and Ultralytics licensing needs review. |
| [EdgeFirst Profiler documentation](https://doc.edgefirst.ai/latest/profiler/) | EdgeFirst Studio · checked 31 Dec 2026 | Official product documentation | On-target validation of capture, preprocessing, inference and postprocessing; accuracy metrics, per-stage timing, traces and offline runs. | Confirm target/runtime support; offline measurement and optional Studio publishing are separate. |

### Repositories

| Repository | Publisher / license | Scope | Adoption notes |
|---|---|---|---|
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | OpenAI · MIT | Python agents, tools, handoffs, guardrails, tracing and sandbox-agent examples. | Useful reference for a future runner architecture; not adopted by this repository. Audit dependency versions and security advisories before integration. |
| [Roblox/creator-docs](https://github.com/Roblox/creator-docs) | Roblox · CC BY 4.0 prose / MIT code samples | Source for Creator Hub guides, tutorials and read-only Engine API reference. | Preserve attribution for prose; use the correct license for code samples. |
| [EdgeFirstAI/hal](https://github.com/EdgeFirstAI/hal) | EdgeFirstAI · Apache-2.0 | Rust hardware abstraction, tensor/image processing, model-output decoding and tracking with Python/C bindings. | A library, not a turnkey CV model or hosted inference service; validate supported devices/backends. |

## Engineering implications for Workflow

1. **Roblox:** evaluate Headless Studio only as an opt-in development experiment. Keep the current Studio MCP + Git/Rojo path as the documented baseline until EAP gaps close. Never run multiple agents against the same place file concurrently.
2. **Computer Vision:** add complete pipeline timing to the benchmark contract. Record capture, decode, preprocessing, inference, postprocessing, output/render, accuracy, p50/p95, memory, power and dropped frames on the target device. EdgeFirst Profiler is a candidate tool, not an adopted dependency.
3. **Coding agents:** use the Agents SDK material as a comparison/reference, not an automatic migration mandate. The existing bounded Responses API runner remains the current implementation.
4. **Licensing:** OpenAI Agents SDK is MIT; Roblox Creator Docs prose is CC BY 4.0 and its code samples MIT; EdgeFirst HAL is Apache-2.0. These licenses are not interchangeable.
5. **Evidence:** all 11 new ledger entries remain source-bundle-claimed-verified = No. Metadata checks do not independently validate vendor performance claims, tutorial correctness or this repository's implementation.



## Added 1 January 2027 — creator video source (metadata-only)

- **Aiden Johnston — Instagram `@aidendjohnston`:** [profile](https://www.instagram.com/aidendjohnston/), indexed post [“day 147”](https://imginn.com/p/DhMZBU0Trgd/) dated 21 December 2026. One post mirror was indexed; neither the direct profile nor post media could be retrieved. Comments ask about package-distribution thresholds, hardware and token usage, but these are not creator claims. Full video review is pending original accessible media. See [source review](INSTAGRAM_AIDENDJOHNSTON_REVIEW_2027-01-01.md) and [social-video queue](../../data/research/social_video_sources.csv).
