# Project Codex agents

This directory contains project-scoped custom agent definitions. Codex clients that support project agents can load these roles from `.codex/agents/`.

## Roles

| Agent | Use it for | Write access |
|---|---|---|
| `explorer` | Map code paths, symbols, tests and evidence | No; feature-reduced and instructed read-only |
| `research_scout` | Discover sources and extract claim-level provenance | No; feature-reduced and instructed read-only |
| `reviewer` | Independent correctness, security and regression review | No; feature-reduced and instructed read-only |
| `docs_researcher` | Verify current product/API documentation | No; feature-reduced and instructed read-only |
| `worker` | One scoped implementation after exploration | Only the parent-approved task scope |

## Example Codex request

```text
Review this change using the project subagents.
Have explorer map the affected code paths, docs_researcher verify any API assumptions,
and reviewer independently inspect correctness, security and test gaps.
Keep all three read-only, assign non-overlapping scopes, wait for all results,
and return concise findings with file/line or URL references, tests not run,
uncertainty and actual usage if available. Do not edit or merge.
```

For implementation, use one worker only after the supervisor has accepted the exploration and defined allowed paths. Run a separate reviewer afterward.

## Limits and permission inheritance

- Repository default: at most three concurrent child threads.
- No recursive spawning; one retry maximum per child.
- No model is hard-coded; child model/reasoning defaults inherit from the parent unless explicitly routed to a supported choice.
- Child agents inherit the parent session's permissions, sandbox, approval mode, provider and MCP servers.
- Custom instructions and feature flags do not create an independent OS sandbox. Keep parent permissions restrictive and use a separate restricted environment for hostile workloads.
- Native ChatGPT web subagents are hosted and distinct from this project-local Codex configuration.

Subagents do additional model/tool work and can increase total tokens. Record provider-reported usage and compare against a single-agent baseline before claiming savings.
