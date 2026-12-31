# AI Optimization Infrastructure — Project History, Audit & Roadmap

**Audit snapshot:** 31 December 2026 (UTC)  
**Repository:** [sadeque-lang/ai-optimization-infrastructure](https://github.com/sadeque-lang/ai-optimization-infrastructure)  
**Production field guide:** [ai-optimization-field-guide.vercel.app](https://ai-optimization-field-guide.vercel.app)  
**Purpose:** A durable hand-off record of the project's goals, work completed, evidence, failures, current limitations, and next actions.

> **Evidence rule:** “Implemented” means code/configuration or documentation exists. “Passed” means a named check or run succeeded. “Live” means a deployment record reports READY. None of these automatically proves end-user behavior, recurring operation, model quality, or production readiness. This document deliberately separates those claims.

---

## 1. The goal — what we are building and why

The supplied *AI Optimization Master Bundle & Automated Collector Suite* defines the central goal: build an evidence-backed, low-cost, reproducible AI engineering workspace that improves speed, accuracy, reliability, and operating cost without defaulting to opaque autonomous-agent loops.

The architecture has six layers:

1. **Inference and routing:** choose a suitable runtime/model path for the workload; measure latency, throughput, cache reuse, memory, and cost.
2. **Context and retrieval:** ingest versioned knowledge, use hybrid dense + lexical retrieval, rerank, and preserve provenance.
3. **Orchestration and context hygiene:** prefer deterministic routing, chaining, parallelization, bounded tools, checkpoints, and recoverable context handling.
4. **Coding pipeline:** make small isolated changes, use tests, run deterministic checks, independently review diffs, and require human approval for sensitive operations.
5. **Prompt optimization and training:** measure first; optimize prompts/programs before paying the cost of fine-tuning.
6. **Evaluation and observability:** turn real failures into outcome-graded tests; track quality, latency, cost, and regressions.

The repository also hosts supporting workstreams: research collection, Computer Vision evaluation, bounded AI-assisted coding, Roblox development, and Steam/co-op game-development workflows.

### Operating principles

- Evidence over hype: distinguish vendor documentation, research evidence, local test results, and verified integration behavior.
- Prefer open-access, self-hostable, low-friction tools where practical.
- Automate deterministic work; bound agent loops and tool permissions.
- Keep generated outputs as reviewable artifacts rather than silently committing them.
- Require explicit human approval for paid compute, production publishing, destructive actions, account permission changes, and governance changes.
- Never store API keys, cookies, signing keys, or other credentials in source control.

---

## 2. What has been built and changed

### Repository structure and governance

The repository was reorganized into clear workstream folders:

- `.github/` — GitHub Actions and contribution templates.
- `src/aiopt/` — Python collector package.
- `tools/` — bounded automation runners and queue examples.
- `config.json` — current collector configuration.
- `data/research/` — research data and source-verification ledger.
- `evaluation/benchmarks/` — benchmark task definitions and result templates.
- `tests/` — automated regression tests.
- `templates/roblox/` — Roblox/Rojo starter scaffold.
- `docs/architecture/`, `docs/operations/`, `docs/research/`, `docs/automation/`, `docs/computer-vision/`, `docs/game-development/`, `docs/references/`, `docs/workstreams/` — categorized documentation.
- `website/` — static field-guide site.

Compatibility pointers were retained for selected older documentation paths. The root README and documentation index were updated to explain the structure and current implementation boundaries.

### Pull requests and notable repository milestones

| PR / change | Result | What it contributed |
|---|---|---|
| #3 | Merged | Collector safety controls. |
| #4 | Merged | Repository quality CI. |
| #15 | Merged | Collector reliability fixes after malformed/stale feeds and GitHub query errors. |
| #16 | Merged | Updated the OpenAI runner model configuration after the original model returned `model_not_found`. |
| #17 | Merged | Execution-evidence documentation and more accurate status boundaries. |
| #20 | Merged | Repository organization, website upgrade, source registry/evidence policy, and Vercel GitHub Actions workflow. |
| #18 | Open; not merged | Source-ledger normalization/status correction. Recheck its diff against current main before deciding whether to rebase, supersede, or close. |
| #19 | Open; not merged | Platform documentation branch. Its changes were stacked into the work merged through #20; compare before closing so no unique changes are lost. |

PR #20 was squash-merged to main as commit `3be26da22351cacca91e70a337f10544a1d389f9`. PR #19 was not separately merged. The later deployment fix and hardening commits are listed below.

### Research collector

Implemented adapters currently documented as supported: RSS/Atom, arXiv public API, and GitHub repository search. YouTube and Instagram are explicitly not implemented as working adapters; other platform analytics/sales integrations are not claimed.

A one-off hosted artifact-only run succeeded:

- Run: [52877449348](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877449348)
- Discovered 236 raw candidates.
- Inserted 140 after filtering and deduplication.
- Reported 75 RSS/Atom and 65 GitHub records.
- Uploaded CSV, SQLite state, Markdown digest, and run log as an artifact.
- Generated data was not committed to the repository.

PR #15 repaired feed endpoints/XML handling and GitHub query behavior after the first smoke run encountered a malformed LangChain RSS response, a stale vLLM feed, and GitHub 422 responses.

A recurring collector schedule is configured for 20:00 UTC (02:00 Asia/Dhaka). **A successful one-off run does not prove that the scheduled trigger has executed.** No scheduled-event run was confirmed in the audit evidence available for this report.

### OpenAI bounded runner

- A hosted smoke run succeeded: [52877372438](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52877372438).
- It authenticated using a GitHub Actions secret and successfully exercised the allowlisted `read_file` tool against the README.
- The first configured model returned `model_not_found`; PR #16 changed the model configuration.
- This proves an API/tool-call smoke path, **not** a full autonomous coding task, a correct patch, or a continuously running worker.
- The old API key was revoked. Do not reintroduce it or place credentials in chat/source files.

### Hugging Face, Computer Vision, Roblox, and Steam

- **Hugging Face:** integration/discovery documentation and a private evaluation registry exist. A free Jobs/VM attempt returned HTTP 402. No persistent VM, GPU, or paid job was created or is claimed to be running.
- **Computer Vision:** research coverage, task roster, and evaluation contract are documented. No model/dataset benchmark baseline has been established.
- **Roblox:** starter template and CI guidance exist. No live Studio runtime, DataStore, multiplayer, or production publishing integration has been verified.
- **Steam:** platform, networking, and playtest guidance exists. No live Steamworks App ID, SteamPipe, partner-account, or playtest integration is configured.

### Evidence and documentation

- A curated trusted-source registry and source-verification ledger were added.
- The registry distinguishes primary technical documentation, primary research/data, secondary material, and unverified claims.
- The original bundle's 39 “verified” labels are inherited claims, not automatic endorsements. Publisher documentation proves what a publisher documents; it does not prove that our integration works.
- Discovery scores are heuristic triage, not calibrated confidence or independent verification.
- Documentation now describes architecture, operations, data contracts, branch strategy, research, automation, Computer Vision, Roblox, and Steam.

### Public field guide

A static site was created in `website/` to explain the system's what/how/why, six layers, workstreams, repository structure, evidence policy, and guardrails. It includes responsive layouts, interactive layer selection, workstream filters, search, and documentation/source links.

Vercel project: `ai-optimization-field-guide`  
Production domain: [https://ai-optimization-field-guide.vercel.app](https://ai-optimization-field-guide.vercel.app)

---

## 3. Deployment incident — what failed and why

### First GitHub Actions deployment attempt

After PR #20 was merged, the first Vercel workflow run failed:

- Workflow run: [52888740933](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52888740933)
- Repository quality workflow in the same commit passed.
- Vercel authentication worked: the workflow installed the CLI, pulled project settings, and completed the build step.
- Deployment failed because the workflow's default working directory was `website/`, while the Vercel project itself already had `website` configured as its Root Directory.
- Vercel therefore resolved the requested path as `website/website`, which does not exist.

This was a path/configuration mismatch, not a missing token or failed site build.

### Corrective change

Commit `1dfc872cb65ba522bbc11de0313cecaedde7a073` changed the workflow to:

1. Run from the repository root.
2. Link the existing Vercel project from the root.
3. Let Vercel apply its configured `website/` Root Directory exactly once.
4. Pull the appropriate production/preview settings.
5. Build and deploy the prebuilt output.

### Successful production verification

The corrected workflow succeeded:

- Vercel workflow run: [52888969073](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52888969073) — **success**.
- Repository quality run: [52888969157](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52888969157) — **success**.
- The Vercel job's project-link, settings-pull, production-build, and production-deploy steps all completed successfully.
- Vercel reported the deployment as **READY**:
  - Deployment ID: `dpl_ApeibSncLgHMYfRfoYZbsGtaAcCo`
  - Deployment URL: [https://ai-optimization-field-guide-8j225rl1t-azman-sadeque.vercel.app](https://ai-optimization-field-guide-8j225rl1t-azman-sadeque.vercel.app)
  - Stable production alias: [https://ai-optimization-field-guide.vercel.app](https://ai-optimization-field-guide.vercel.app)
  - Deployed commit: `1dfc872cb65ba522bbc11de0313cecaedde7a073`

This verifies the GitHub Actions-to-Vercel production deployment path for that commit. It does not replace an anonymous browser smoke test of every page and interaction.

### Deployment hardening now applied

Follow-up workflow hardening commits:

- `e7eb25f49adde0b64474816119c378017b3463f3` pins the Vercel CLI to the exact version that succeeded (`69.12.0`) instead of floating `latest`, and adds a 15-minute job timeout.
- `0641e81164fe5cfa6de134cebbfa830cb1a87920` pins `actions/checkout@v5.0.0` and `actions/setup-node@v5.0.0` to their immutable commit SHAs. These versions use the Node 24 action runtime; the runner in the successful run supports it. Node setup for the site remains Node 22. Package-manager auto-caching is disabled because the static site has no dependency install step.

### Pinned-CLI deployment verification

The hardening commit was also verified:

- Vercel workflow run: [52889509913](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52889509913) — **success**.
- Repository quality run: [52889509830](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52889509830) — **success**.
- The pinned Vercel CLI install, root-level project link, settings pull, production build, and production deployment all completed successfully.
- Latest confirmed production deployment: `dpl_Af6GagGZfho7tTShv3P8859MKaR6`, state **READY**, deployed commit `e7eb25f49adde0b64474816119c378017b3463f3`.
- Production alias remains `https://ai-optimization-field-guide.vercel.app`.

This closes the specific root-directory, floating-CLI, and Node 20 action-runtime warnings for the tested path. The action runtime warning disappeared after the v5 SHA pins; the remaining `punycode` deprecation messages originate from the Vercel CLI dependency chain and did not fail deployment. The later documentation/README/test commits do not change website source or deployment workflow, so they do not trigger a new Vercel deployment.

---

## 4. Audit results — current state and residual risks

| Area | Evidence-backed status | Remaining risk / qualification |
|---|---|---|
| Main branch | Latest confirmed main commit at this audit update is `1c53499a8114eda8c3c24cf49c9eef66e5282a7b`; the last code/test change is `6fa27a87d5af4fc9b877e59041737ba9e13aae68`, followed by documentation-only updates. | Main remains unprotected; review branch governance. |
| Repository quality CI | Python compile, tests, JSON validation, website JS syntax, and website/data static tests passed on runs 52889718600, 52889823253, and 52889865093. The latest run executed 27 tests. | This does not test every external integration or browser interaction. |
| Vercel deploy | Corrected and pinned-CLI/Node24-action production workflows succeeded on runs 52888969073, 52889509913, and 52889650531; latest deployment is READY at commit `0641e81`. | Test the public site anonymously and exercise every page/interaction. |
| Vercel credential | Deployment workflow successfully linked, pulled settings, and deployed. | Secret value was not read or exposed; rotate if it was ever shared outside GitHub. |
| Website source | Static HTML/CSS/JS and Vercel headers config are present in `website/`; static regression checks now validate local assets, unique/matching DOM IDs, security headers, JavaScript syntax, and Vercel JSON. | No full browser-based responsive/accessibility/link smoke test was evidenced here. |
| Collector | One-off collection and artifact upload passed. | Scheduled trigger still needs a real schedule-event run. |
| OpenAI runner | One-off API/tool-call smoke passed. | Full coding task, patch creation, independent review, and budget enforcement still need end-to-end proof. |
| Hugging Face | Documentation and discovery workflow exist. | No VM/GPU/Job is running; free attempt returned HTTP 402. |
| Computer Vision | Research/evaluation plan exists. | No measured benchmark baseline. |
| Roblox / Steam | Documentation and starter scaffolding exist. | No live platform integration or production publishing. |
| Open PRs | #18 and #19 remain open and are not confirmed merged. | Reconcile each against main; avoid merging stale/duplicate changes blindly. |
| Branch protection | Main was reported as unprotected; current branch API read also reported `protected: false`. | A failed or unreviewed change can reach main. Enabling rules is a governance change and needs explicit approval. |

### Additional warnings seen in logs

- Earlier GitHub runner logs warned that `actions/checkout@v4` and `actions/setup-node@v4` targeted Node 20. The Vercel workflow now pins v5.0.0 of both actions to immutable SHAs; the Node 20 runtime warning no longer appears in the verified run.
- Vercel CLI emitted a warning that a local `vercel build` is not running on Vercel and system environment variables are not available. The current website is static and the build succeeded; if server-side functions or build-time secrets are introduced, validate this behavior explicitly.
- The project settings response showed SSO protection enabled for deployments except custom domains. Confirm that the intended public production hostname is accessible without signing in; the web inspection tool could not independently load the page, so public anonymous access is not claimed as tested.

### Source-ledger integrity defect found and fixed

The 49-row main-branch ledger was not rectangular: 39 records parsed as 10 columns even though the header had 7, because a repeated review-gate phrase had been placed outside the quoted notes field. Ten records already had the correct width. The normalized 49-row, seven-column ledger from the existing ledger-fix branch was applied to `data/research/source_verification_ledger.csv` without merging the stale PR wholesale. The normalized ledger passed quality CI on run [52889823253](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52889823253).

A regression test was added so every row must match the seven-column header and IDs must be unique. It passed as part of the latest 27-test run [52889865093](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52889865093).

### Website static regression coverage

Added `tests/test_website.py` and extended `.github/workflows/quality.yml` to validate:

- Local HTML/CSS/JS entrypoint assets exist and remain inside the website folder.
- JavaScript `getElementById` references all exist in the HTML, and IDs are unique.
- Vercel security headers remain present.
- The source-verification CSV remains rectangular and IDs remain unique.
- `website/app.js` parses with Node, and `website/vercel.json` is valid JSON.

Latest quality run [52889865093](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52889865093) passed all 27 tests and the Node syntax check.

### What “make sure it doesn't break again” can realistically mean

No workflow can be guaranteed never to fail. The practical target is to make failures deterministic, visible, bounded, and recoverable:

- Pin deploy tooling to a tested version.
- Keep a timeout and concurrency cancellation.
- Run tests and config validation before deploy.
- Keep fork PRs from receiving deployment secrets.
- Preserve human approval for risky operations.
- Verify each production deployment by commit SHA and READY state.
- Add a browser smoke test and branch protection before treating the delivery path as hardened.

---

## 5. What worked

1. Repository safety and quality automation was added and the latest confirmed quality run passed.
2. Collector reliability issues were diagnosed and fixed; the one-off hosted collection produced review artifacts.
3. The bounded OpenAI API/tool-call smoke completed after correcting the model configuration.
4. Repository documentation was reorganized and the public field guide was built.
5. The Vercel token/connection worked; the deployment failure was isolated to the duplicated root directory.
6. The root-directory correction fixed the deployment path; GitHub Actions successfully produced a READY production deployment.
7. The README production link was updated to use the stable project domain.
8. Vercel CLI version pinning and a deployment timeout were added as follow-up hardening.

## 6. What failed, was blocked, or remains unproven

- **Vercel first deploy:** failed because `website/` was applied twice. Corrected and subsequently passed.
- **Initial model selection:** `gpt-5-mini` returned `model_not_found`; configuration was changed. This did not prove full coding quality.
- **Initial collector smoke:** malformed/stale feeds and GitHub 422 responses; adapter/query handling was repaired.
- **Hugging Face free compute attempt:** HTTP 402; no VM/job was started.
- **Scheduled collector:** configured but no schedule-triggered run verified.
- **OpenAI coding workflow:** tool-call smoke passed, but full task-to-patch-to-review run remains pending.
- **CV, Roblox, Steam:** planning/documentation exists, but live integrations and benchmark evidence remain absent.
- **Public website UX:** deployment READY is verified; anonymous browser, mobile, accessibility, and link checks remain unverified.
- **Branch governance:** main remains unprotected in the latest branch read; protection has not been changed.

---

## 7. Next actions — safest order

### P0 — finish deployment verification

1. **Completed:** repository quality and Vercel deployment both passed after the pinned-CLI and Node 24 action changes on commit `0641e81164fe5cfa6de134cebbfa830cb1a87920` (runs `52889650564` and `52889650531`).
2. **Completed:** Vercel production deployment `dpl_5UtwtvQBcKaCfiw4iCWBnDP4W8jg` is **READY** and its commit SHA matches `0641e81`.
3. Open the stable production URL in a signed-out/incognito browser and test the main navigation, layer selector, filters, search, responsive mobile layout, and all documentation/source links.
4. If SSO blocks the intended public URL, adjust Vercel deployment protection only after confirming the desired public/private access policy.

### P1 — repository governance and open PR cleanup

5. Review PR #18 and #19 against current main. Rebase only unique, still-needed changes; close duplicates only after confirming no unique commits or files would be lost.
6. Obtain explicit approval to enable branch protection/rules on main. Recommended minimum: require the repository quality check, require PR review, block force pushes, and disallow direct pushes where practical.
7. Keep the v5 action SHA pins under review for security updates; only upgrade them after checking the release and rerunning CI.

### P2 — close the automation evidence gaps

8. Trigger and verify one scheduled collector event; confirm artifact contents and record the run ID.
9. Run one complete bounded OpenAI coding task in a disposable branch: task intake → plan → tests → patch → independent checks → PR. Confirm the tool allowlist and budget/step limits.
10. Establish a reproducible Computer Vision benchmark baseline before selecting or fine-tuning models.
11. Only attempt Hugging Face compute again after selecting a confirmed free/authorized execution option; do not create paid jobs without approval.
12. For Roblox and Steam, define a small integration proof before enabling credentials or publishing.

### P3 — quality and observability

13. Add automated link checking and HTML/JS smoke checks to CI.
14. Add browser-based smoke tests for desktop/mobile navigation and interactive controls.
15. Add deployment notifications/rollback instructions and a simple production health check.
16. Turn real workflow failures into regression tests and maintain a dated evidence log.

---

## 8. Operational links

- [Repository](https://github.com/sadeque-lang/ai-optimization-infrastructure)
- [GitHub Actions](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions)
- [Vercel deployment workflow](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/workflows/vercel-deploy.yml)
- [Vercel project](https://vercel.com/azman-sadeque/ai-optimization-field-guide)
- [Production field guide](https://ai-optimization-field-guide.vercel.app)
- [PR #18 — source ledger](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/18)
- [PR #19 — platform documentation](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/19)
- [PR #20 — repository/site integration](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/20)

---

## 9. Audit conclusion

The project has moved from a source blueprint and partially working scripts to a structured repository with CI, research collection artifacts, bounded automation experiments, extensive documentation, a public field-guide site, and a verified GitHub Actions → Vercel production deployment path.

The most important deployment failure was identified precisely and corrected. The next hardening step is to verify the pinned-CLI workflow run, test the production site as an anonymous visitor, and protect main with approved branch rules. The broader AI automation work is not yet fully autonomous or production-complete: scheduled collection, full coding tasks, CV benchmarks, persistent compute, and live game-platform integrations remain explicit follow-up work.

---

## 10. Update — governance and automation foundation (31 December 2026)

This section supersedes older status statements in this document where they conflict with the evidence below.

### Main-branch governance

**Verified active:** GitHub repository ruleset `main` (ID `30948594`) is active and targets the default branch. Its current configuration requires pull requests, requires the `python-tests` status check, requires review-thread resolution, blocks branch deletion and non-fast-forward updates, and has zero required approvals. No bypass actors are configured.

The branch endpoint reports `protected: true`; its legacy branch-protection sub-object still reports `enabled: false`. The active ruleset is the operative protection mechanism. Do not describe main as unprotected based solely on the legacy field.

### Shared automation control plane — implemented, not yet a running agent

PR [#21](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/21) adds the first shared automation foundation:

- Typed task contract with topic, objective, acceptance criteria, allowlisted tools, write scope, budget, timeout, retry limit, risk and approval policy.
- Deterministic topic router for AI research, Computer Vision, Roblox, Steam and platform engineering.
- Strict task state transitions and atomic JSON checkpoint persistence.
- Verification and human-review gates before completion.
- Offline tests for contract validation, routing, transitions and persistence.

The latest recorded quality run for PR #21 is [52890604885](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52890604885), completed successfully. It ran Python compilation, the test suite, JSON configuration validation and website JavaScript syntax validation.

**Boundary:** this foundation does not yet call an LLM, execute arbitrary tools, run a background worker, or perform external side effects. PR #21 remains a proposed change until merged.

### Automated systems inventory and integration direction

The repository already contains several automation assets. The next step is to connect them through the shared task contract rather than replace working components:

| System | Existing asset / evidence | Integration status |
|---|---|---|
| Research collection | `src/aiopt/collector.py`, scheduled collector workflow, CSV/SQLite/digest outputs; one hosted artifact run succeeded | Existing collector is the first adapter candidate. Scheduled recurrence still needs a verified schedule-event run. |
| OpenAI task runner | `tools/openai_overnight_runner.py`; hosted allowlisted `read_file` smoke succeeded | Not yet proven as an end-to-end coding agent; integrate only behind bounded task/tool contracts. |
| Claude/local runner | `tools/overnight_runner.py` and queue example | Local authenticated CLI workflow; not a persistent hosted service. |
| Computer Vision | Research/evaluation documentation and benchmark planning | No measured baseline or live model execution integration yet. |
| Roblox | Rojo starter scaffold and quality guidance | No verified Studio, live DataStore, multiplayer or publishing integration. |
| Steam/co-op | Benchmark task and release/playtest documentation | No verified Steamworks partner, SteamPipe or public release integration. |
| Platform/website | Repository quality CI and Vercel deployment workflow | CI and deployment path have successful runs; browser-level public UX checks remain outstanding. |

### Active implementation sequence

1. Keep PR-based changes under the active main ruleset.
2. Build a source-aware research adapter around the existing collector's stored records. Validate source URLs and required fields, classify candidates into the declared topic taxonomy, and emit source-linked review artifacts.
3. Keep machine-generated summaries/claims explicitly marked as candidates. Do not call deterministic keyword classification “AI understanding,” and do not promote trust labels automatically.
4. Connect the OpenAI and local Claude runners only after tool allowlists, timeouts, retry limits, budget checks, redacted logs and artifact verification are enforced by the shared control plane.
5. Add Computer Vision, Roblox and Steam adapters incrementally, each with a reproducible acceptance test and a permission boundary.
6. Verify a scheduled collector run and a complete bounded model-assisted task before describing either system as operational.

### Current evidence limits

- CI passing proves the tested repository checks passed; it does not prove model quality or unattended production readiness.
- Existing collector success is a one-off hosted run, not proof of a successful recurring schedule.
- No persistent VM, paid GPU, always-on worker, or fully autonomous coding system is claimed.
- No external account mutation, paid compute, publishing, merge, or destructive action is authorized by this update.

### Research intelligence adapter — first implementation slice

A follow-on branch, `feat/research-intelligence-adapter`, now adds an initial deterministic adapter around the collector's existing SQLite database:

- Opens the collector database in read-only mode.
- Normalizes source URLs and removes duplicate canonical URLs from the review batch.
- Routes records using explicit keyword rules to AI research, Computer Vision, Roblox, Steam, or platform engineering.
- Preserves source title, publisher, URL, collection date, snippet and heuristic discovery metadata.
- Produces a Markdown review queue, JSON candidate snapshot and JSONL proposed review tasks in a separate output directory.
- Labels every record `candidate_unverified`; follow-up tasks have no allowed tools and require human approval.
- Does not generate claims, call a model, access the network, modify the collector database, commit research, publish content or promote source trust.

Added tests cover topic routing, URL normalization, read-only database behavior, provenance preservation, approval flags and artifact creation. The adapter is documented at [RESEARCH_INTELLIGENCE_ADAPTER.md](../automation/RESEARCH_INTELLIGENCE_ADAPTER.md). **CI verification passed** on [run 52892114786](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52892114786) for branch head `dbc2b833f7305f82dbda002573b1cb807fd9badd`. The run completed Python compilation, all unit tests, JSON validation and website JavaScript syntax checks. The adapter still needs a representative collector database run before it can be described as operational.


The research adapter is proposed in [PR #22](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/22), stacked on PR #21. PR #22 remains open and unmerged. Its successful PR quality run is [52892114786](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/52892114786).
