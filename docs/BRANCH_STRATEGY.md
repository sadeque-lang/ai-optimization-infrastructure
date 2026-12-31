# Branch strategy

## Principles
- `main` is the integration branch, not a working scratchpad.
- Each independent workflow, data domain and research track has its own branch.
- Branches are long-lived workstreams; feature branches should be short-lived and merge back through PRs.
- Do not merge one workstream's generated data or unrelated docs into another workstream.
- Shared contracts and integration decisions live in `MASTER_PLAYBOOK.md` and `docs/REPOSITORY_AUDIT.md`.

## Workstream branches

| Branch | Ownership | Key paths |
|---|---|---|
| `workflow/research-collector` | Scheduled public-source collection | nightly workflow, collector, config, collector tests |
| `workflow/openai-runner` | Manual bounded OpenAI task runner | openai workflow, runner, tests, runner docs |
| `workflow/roblox-quality` | Roblox template CI | Roblox workflow and template |
| `workflow/repository-quality` | Repository-wide quality gates | quality workflow, Python tests and packaging |
| `data/research-catalog` | Collected research records | research CSV/SQLite and reports |
| `data/source-verification` | Claim-level provenance | source ledger and research register |
| `research/computer-vision` | CV models, datasets and evaluation | CV workflow charter, queries and benchmarks |
| `research/roblox` | Roblox platform/security/production research | Roblox audit, template and benchmarks |
| `research/steam` | Steam/networking/playtest/market research | Steam audit, playtest and release benchmarks |
| `docs/master-playbook-audit` | Architecture and governance | master playbook, audit, branch strategy |

## Merge flow
1. Open a PR from one workstream branch into `main`.
2. Run shared quality checks plus the relevant domain workflow.
3. Review source provenance and generated-data diffs separately.
4. Merge only after required checks and human review.
5. Delete short-lived feature branches after merge; retain workstream branches if active.

## Current caveat
The repository's default branch is unprotected. Branches were created, but GitHub branch protection/rulesets have not been enabled. Configure required status checks and prevent force-pushes in repository settings before relying on this strategy.
