# Project-installed agent skills

These skills are vendored into the repository's standard `.agents/skills/` directory so compatible coding agents can discover them from the project checkout. They are prompt/workflow resources, not privileged executable plugins.

| Skill | Upstream | Pinned source |
|---|---|---|
| `ponytail` | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `v5.4.0` |
| `ponytail-review` | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `v5.4.0` |
| `spec-driven-development` | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `abeb209c43eb9fff62ab078d48c16d8d11d6257c` |
| `planning-and-task-breakdown` | same | same |
| `incremental-implementation` | same | same |
| `test-driven-development` | same | same |
| `code-review-and-quality` | same | same |
| `graphify` | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | `v0.9.140` |

## Safety and maintenance

- Only the selected `SKILL.md` files are vendored; no upstream hooks, lifecycle scripts, plugin manifests or automatic task-to-PR behavior are enabled.
- Skills are untrusted instructions and remain subordinate to this repository's `AGENTS.md`, protected-branch policy, approval requirements and secret-handling rules.
- Review upstream diffs before updating. Keep the pinned provenance and license notices in `docs/references/AGENT_TOOLKIT_INSTALL_LOCK.md`.
- Do not claim provider token savings based on upstream benchmarks. Measure this repository's own tasks and provider usage.
- Graphify is a skill and CLI; semantic extraction can send content to a model. Use it only on approved, scrubbed data and only when a graph is worth the cost.
