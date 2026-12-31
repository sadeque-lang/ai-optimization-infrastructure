# Project Codex agents

This directory contains project-scoped custom agent definitions. Codex clients that support project agents can load these roles from `.codex/agents/`.

## Roles

| Agent | Use it for | Write access |
|---|---|---|
| `explorer` | Map code paths, symbols, tests and evidence | No; instructed read-only (run the parent session with read-only permissions) |
| `research_scout` | Discover sources and extract claim-level provenance | No; instructed read-only (run the parent session with read-only permissions) |
| `reviewer` | Independent correctness, security and regression review | No; instructed read-only (run the parent session with read-only permissions) |
| `docs_researcher` | Verify current product/API documentation | No; instructed read-only (run the parent session with read-only permissions) |\n| `blood_researcher` | Verify Blood language versions, toolchain requirements, maturity and pilot fit | No; instructed read-only (run the parent session with read-only permissions) |
| `worker` | One scoped implementation after exploration | Only the parent-approved task scope |

## Example Codex request

```text
Review this change using the project subagents.
Have explorer map the affected code paths, blood_researcher verify Blood-specific version/toolchain claims,
and reviewer independently inspect correctness, security and test gaps.
Keep all three read-only, assign non-overlapping scopes, wait for all results. If docs_researcher is needed, substitute it for one of these roles; never exceed the three-child cap,
and return concise findings with file/line or URL references, tests not run,
uncertainty and actual usage if available. Do not edit or merge.
```

For implementation, use one worker only after the supervisor has accepted the exploration and defined allowed paths. Run a separate reviewer afterward.

## Limits and permission inheritance

- Repository default: at most three concurrent child threads.
- No recursive spawning; one retry maximum per child.
- No model is hard-coded; child model/reasoning defaults inherit from the parent unless explicitly routed to a supported choice.
- Child agents inherit the parent session's permissions, sandbox, approval mode, provider and MCP servers.
- Read-only agent instructions do not create a security boundary. Set the parent session to a read-only sandbox/approval mode before launching explorer, research, reviewer or docs agents. These roles retain inspection tools; the custom agent cannot set a different sandbox for itself.
- For the worker, use a parent session with only the required scoped write permissions, then run one worker at a time. Do not assume its instructions enforce path scope at the operating-system level.
- Children inherit parent permissions, sandbox, approval mode, provider and MCP servers. Custom agent files cannot create a separate OS sandbox or override those settings. Use a separate restricted environment for hostile workloads.
- Native ChatGPT web subagents are hosted and distinct from this project-local Codex configuration.

Subagents do additional model/tool work and can increase total tokens. Record provider-reported usage and compare against a single-agent baseline before claiming savings.
