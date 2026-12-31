# Subagent integration options and source review

**Reviewed:** 31 December 2026  
**Status:** Architecture guidance integrated; optional cross-model MCP bridge is research-only and not installed or executed.

## Executive decision

Use native ChatGPT/Codex subagents as the default when the user's eligible ChatGPT surface or supported Codex client provides them. Keep this repository's Python research scout as a deterministic, model-free metadata triage worker. Evaluate `gpt-subagents-api` only as an optional Claude-Code-to-OpenAI bridge after a security and cost pilot; it is not a replacement for native ChatGPT/Codex delegation and is not currently part of the runtime.

## Source comparison

| Source | What it supports | Integration decision |
|---|---|---|
| [OpenAI/ChatGPT Learn — Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents?surface=app) | ChatGPT web delegation on eligible accounts; explicit requests at most intelligence levels; Codex desktop/CLI/IDE native delegation; custom TOML roles; parent permission/provider/MCP inheritance; extra model/tool token usage. | Primary product behavior reference. Preserve client/eligibility caveats and permission inheritance. |
| [Wally-Ahmed/gpt-subagents-api](https://github.com/Wally-Ahmed/gpt-subagents-api) | Community MCP server/CLI exposing `ask_gpt`, `list_patterns`, `get_pattern`; lets Claude Code call a selected OpenAI model; requires Node 18+ and an OpenAI API key; includes worker and cross-model expert patterns; MIT license is listed by the repository. | Optional candidate only. No dependency, key, MCP server or provider call added. Review code, dependency tree, secret handling, data egress, model allowlist, budgets and license before a sandboxed pilot. |
| [Codex docs — Subagents and task delegation](https://www.codex-docs.com/en/docs/agent-configuration/subagents) | Independent investigations, one editor per file, reconcile findings in parent, scoped task outputs, reusable role TOML and concurrency settings. | Secondary explanatory reference. Prefer official ChatGPT Learn docs for product behavior; use this for operational patterns, not as authority over account availability. |

## Recommended routing

1. **ChatGPT web:** Ask explicitly for independent parallel investigations when available. The hosted subagents use the session's available tools and permissions. Do not assume this repository's `.codex/` files configure ChatGPT web.
2. **Codex desktop / CLI / IDE:** Use the project `.codex/config.toml` and `.codex/agents/*.toml` roles. Keep the parent session read-only for explorer/scout/reviewer/docs roles; use a separate narrowly scoped write-enabled parent for the worker.
3. **Claude Code + OpenAI cross-model opinion:** Treat `gpt-subagents-api` as an optional bridge. It requires a separately supplied OpenAI API key and sends prompt/context to the OpenAI API. Secret redaction described by the project is only a backstop, not a guarantee. Do not pass secrets or private data without an explicit data-handling review.
4. **Repository Python scout:** Keep the current subprocess deterministic and model-free. It does not spawn ChatGPT, Codex or the community MCP bridge; it makes no model/network calls and leaves results `candidate_unverified`.

## Security and cost gates for any bridge pilot

- Pin an exact commit and dependency lockfile; inspect the full source, transitive packages, license and update history.
- Run only in a disposable environment with a dedicated, least-privilege API key and a strict provider budget; never reuse revoked keys or commit credentials.
- Redact and minimize context before egress; treat redaction as best-effort and verify with synthetic secret canaries.
- Allowlist model IDs, tools, file inputs and maximum prompt/output size; impose timeout, retry and concurrency limits.
- Record provider-reported input/output/cached tokens, tool calls, latency, model ID and actual billed cost where available.
- Compare against a single-agent baseline on the same tasks. Include quality, total tokens, cost, latency, retries, coordination overhead and escaped defects.
- Require independent verification of generated code and human approval for merge, production publish, permissions and destructive actions.

## Evidence and limitations

Native subagents perform their own model and tool work, so parallel delegation can increase total token consumption. Context isolation and reduced main-thread noise may improve task quality or time, but savings must be measured rather than assumed. The community bridge's repository README documents its interface and intended patterns; that is not an independent security audit, reliability benchmark or proof of suitability for this project.

The Codex docs URL supplied by the user is a secondary docs site. Where it and the official ChatGPT Learn guide differ, follow current official product documentation and verify behavior in the actual client/version.

## Source links

- https://learn.chatgpt.com/docs/agent-configuration/subagents?surface=app
- https://github.com/Wally-Ahmed/gpt-subagents-api
- https://www.codex-docs.com/en/docs/agent-configuration/subagents
