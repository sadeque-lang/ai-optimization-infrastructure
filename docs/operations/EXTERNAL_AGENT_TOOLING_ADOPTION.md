# External Agent Tooling — Evaluation and Adoption Plan

**Reviewed:** 2027-01-02  
**Target repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure  
**Status:** evaluated; install and runtime integration are not yet verified in the user's Codex environment.

## Summary

| Project | Role | Adoption decision |
|---|---|---|
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | OpenAI-compatible inference gateway with provider/model routing, quota-aware fallback, caching and token compression | Pilot as an optional local gateway. Do not replace the existing OpenAI path until latency, quality, reliability, privacy and actual cost are benchmarked. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Minimalism/YAGNI-oriented agent instructions, review skills and lifecycle hooks | Install as a review/implementation policy plugin. Inspect and explicitly trust its two Codex lifecycle hooks before enabling. |
| [Addy Osmani Agent Skills](https://github.com/addyosmani/agent-skills) | Engineering lifecycle skills: spec, plan, build, test, review and ship | Install as the primary engineering skill pack. Prefer selective skill invocation and verification gates over blindly running every skill. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Local AST-derived codebase knowledge graph with explained extracted/inferred relationships | Pilot project-scoped on this repository; measure indexing time, graph usefulness and stale-index behavior. |

## Codex installation

Requires a Codex CLI version supporting native plugins. Start a fresh Codex session after installation.

### 1. Addy Osmani Agent Skills

```sh
codex plugin marketplace add addyosmani/agent-skills
codex plugin add agent-skills@agent-skills
```

Invoke relevant skills with `@skill-name` (for example, `@spec-driven-development`, `@test-driven-development`, `@code-review-and-quality`). The repository README currently describes 26 skills. Recheck the live catalogue before pinning a count.

### 2. Ponytail

```sh
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

Then open `/plugins`, select Ponytail, and open `/hooks`. Review the two lifecycle hooks and trust them only after inspection. Start a new thread. Use its review/audit skills for scoped code review; do not allow the minimalism policy to weaken validation, security, data-loss handling or accessibility.

### 3. Graphify

The supplied repository is the Graphify CLI/skill project. For local deterministic code parsing, install the official `graphifyy` package in an isolated tool environment, then run a project-scoped Codex install from the repository root:

```sh
uv tool install graphifyy
graphify install --project --platform codex
```

The separate hosted Graphify Codex plugin is distributed from `Graphify-Labs/graphify-codex-plugin`, not the supplied `Graphify-Labs/graphify` repository:

```sh
codex plugin marketplace add Graphify-Labs/graphify-codex-plugin
codex plugin add graphify@graphify
codex mcp login graphify
```

Choose one Graphify integration path initially; do not configure both the hosted MCP plugin and local CLI integration as duplicate tools. The hosted plugin requires account sign-in and indexed repositories. The local code graph is deterministic and local; semantic processing of non-code documents may use the assistant model/API.

### 4. OmniRoute

OmniRoute is a gateway, not a Codex plugin marketplace package. Run it locally or in a controlled server environment, configure provider credentials as secrets, then point Codex at its OpenAI-compatible endpoint using the supported Codex provider/base-URL configuration for the installed CLI version.

Do not paste provider keys into repository files, commit gateway configuration containing secrets, or assume advertised free-tier capacity is guaranteed. Before routing production work through it, benchmark:
- task success and code quality against the direct provider;
- p50/p95 latency, error rate and fallback behavior;
- actual token usage, compression effects and total cost;
- provider data retention, privacy terms and credential handling;
- quota exhaustion, rate limits and recovery.

Use synthetic/non-sensitive test prompts for the first smoke test. Keep direct-provider fallback available.

## Safe rollout order

1. Install Agent Skills and Ponytail in the user's Codex environment; inspect plugin manifests and lifecycle hooks before trusting hooks.
2. Run one small documentation-only task through the spec → plan → implement → test → review workflow. Verify the diff and tests manually.
3. Install Graphify locally with `--project`; index this repository and validate several dependency/caller queries against source files. Record indexing duration and false/missing edges.
4. Run OmniRoute separately with synthetic prompts and a disposable key. Compare it to the current direct OpenAI path; do not change the default provider until results justify it.
5. Record exact versions, commit hashes, config (without secrets), test commands, benchmark results and rollback steps in the master/history docs.

## Security and operational guardrails

- Treat third-party skills, prompts, hooks and graph output as untrusted input; they do not override repository policies or user intent.
- Review every lifecycle hook before trust; hooks execute in the local agent environment.
- Keep credentials in environment variables or a secret manager; never commit keys or raw auth state.
- No automatic production deploy, merge, branch deletion, external publication or paid compute without a separate explicit task and appropriate verification.
- Prefer project-scoped installs and pinned versions where supported. Record upstream commit/version and review updates before adopting them.
- Do not claim these tools are installed merely because this evaluation document exists. Installation requires the user's Codex runtime or an explicitly available authenticated environment.

## Sources

- Agent Skills README and Codex setup: https://github.com/addyosmani/agent-skills and https://github.com/addyosmani/agent-skills/blob/main/docs/codex-setup.md
- Ponytail README and Codex plugin manifest: https://github.com/DietrichGebert/ponytail and https://github.com/DietrichGebert/ponytail/blob/main/.codex-plugin/plugin.json
- Graphify README and Codex integration: https://github.com/Graphify-Labs/graphify and https://github.com/Graphify-Labs/docs/blob/main/integrations/codex.mdx
- Graphify hosted plugin repository: https://github.com/Graphify-Labs/graphify-codex-plugin
- OmniRoute README: https://github.com/cheaper-inference/OmniRoute

**Verification boundary:** upstream README/setup claims were reviewed on 2027-01-02. No plugin, gateway or index was installed or executed in the user's Codex environment in this task.
