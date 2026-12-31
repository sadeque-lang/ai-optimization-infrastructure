# Deployment master plan — Workflow systems

**Updated:** 31 December 2026  
**Purpose:** single release plan for the public portal and every automation workstream.  
**Status convention:** `Implemented` means code/config exists; `CI passed` means a named run passed; `READY` means Vercel reports deployment readiness; none alone proves end-user or production correctness.

## 1. Release policy

1. Work on a feature branch and open a pull request; never push directly to `main`.
2. Inspect current state and dependencies before changing files.
3. Write explicit scope, acceptance criteria, rollback and required approvals.
4. Run deterministic tests and inspect generated artifacts before merge.
5. Use least-privilege credentials, never place secrets in prompts, source or artifacts.
6. Separate preview/staging from production. Human approval is required for public publishing, paid resources, destructive actions and account-level permission changes.
7. Verify the deployed commit and runtime behavior after release. If verification fails, roll back to a known-good commit/deployment.

## 2. System deployment matrix

| System | Target | Current status | Release gate |
|---|---|---|---|
| Workflow field guide | Vercel static site, website/ root | Redesigned portal live; PR #37 production deployment reported READY. Future releases use this gate. | PR Preview, quality CI, production READY, alias/commit match, browser/mobile/accessibility smoke test |
| Research collector | GitHub Actions scheduled runner | Workflow configured; first scheduled event not yet verified in last audit | Successful `schedule` event, valid snapshot artifact, unchanged source DB during review |
| Research review bundle | GitHub Actions artifact | Automatic workflow_run trigger and deterministic adapter implemented; first scheduled E2E pending | Review artifact exists, checksums validate, records remain candidate_unverified |
| OpenAI coding runner | Manual GitHub Actions workflow | Bounded prototype | Full hosted task, test-after-final-patch, scope audit, artifact review and human PR |
| Claude coding runner | User-controlled local host | Local CLI queue runner | Clean worktree, shared TaskSpec integration, enforced path scope, tests, budget/time logs and human review |
| Computer Vision | Benchmark → staging → production | Workflow and metric contract documented; no baseline | Frozen split, model/provenance manifest, quality and end-to-end performance metrics, rollback artifact |
| Roblox | Private dev place → test place → production place | Starter scaffold and documentation; no verified live production integration | Rojo build, Luau lint/type/tests, Studio solo/multiplayer playtests, security/persistence checks, human publish approval |
| Steam/co-op | Local tests → Steam Playtest → SteamPipe | Documentation only; no partner integration verified | App ID/partner access, network test matrix, signed build, playtest approval and manual release authorization |

## 3. Website: Vercel deployment

### Existing infrastructure
- Source directory: `website/`.\n- Latest verified redesigned release: PR #37, commit `6a10fb01adeab88743b1d7e078c39dc8402ab153`, deployment `dpl_6KJoKgAGa7K5K2AX7n9xh3LvLDpu`, stable alias `https://ai-optimization-field-guide.vercel.app`.
- Vercel project: `ai-optimization-field-guide`.
- GitHub Actions workflow: `.github/workflows/vercel-deploy.yml`.
- Existing Vercel project is deployed by CLI from GitHub Actions; it is not Git-connected.
- `VERCEL_TOKEN` is a GitHub Actions secret; never copy it into the repository or chat.
- Pull requests changing `website/**` receive Preview deployments; pushes to `main` deploy Production.

### Release sequence
1. Validate JavaScript syntax and `website/vercel.json`.
2. Open a PR and wait for repository quality CI and Vercel Preview.
3. Inspect preview at desktop and narrow mobile widths; test Ask search, resource filters, workflow expanders, document links and keyboard navigation.
4. Check contrast, headings, focus indicators, external link targets and empty search states.
5. Merge only after required checks pass and review threads are resolved.
6. Verify the Production deployment is READY, source SHA equals merged main, and stable alias resolves to the new deployment.
7. Run a production smoke test for all primary routes/anchors and query interactions.

### Rollback
- Use Vercel to promote a previously verified deployment or redeploy a known-good main commit.
- Confirm stable alias points to the rollback deployment.
- Record deployment ID, commit SHA, reason and follow-up issue in the execution log.

## 4. Research collection and review

### Collector
- Schedule: `0 20 * * *` UTC = 02:00 Bangladesh time.
- Trigger: schedule or manual dispatch.
- Sources: public RSS/Atom, arXiv and GitHub repository search.
- Permissions: read-only repository.
- Output: CSV, SQLite snapshot and reports as an Actions artifact; no automatic data commit.

### Review handoff
1. Collector must finish successfully on `main`.
2. `workflow_run` trigger launches the review bundle workflow.
3. Download the named collector artifact as inert data.
4. Open SQLite in read-only mode; normalize records and preserve original URLs/provenance.
5. Generate Markdown review queue, JSON, JSONL, summary and checksum manifest.
6. Upload the review artifact; human reviewer opens source pages and records claim-level evidence.

### Release/acceptance
- Confirm the source SQLite hash before and after adapter execution is identical.
- Verify every output checksum in the manifest.
- Confirm no candidate trust status is promoted automatically.
- Check that failed/cancelled collector runs do not trigger a review.
- First automatic hosted end-to-end run is still unverified in the current audit snapshot.

### Rollback
Disable schedule/trigger only through a reviewed workflow change. Preserve existing artifacts. Do not mutate or overwrite the source database to recover a review failure.

## 5. Coding automation

### OpenAI
- Manual trigger only.
- TaskSpec, explicit objective/acceptance criteria, allowlisted tools and `src/`, `tests/`, `docs/` write scope.
- Credential reads, workflow edits, dependency-policy edits, arbitrary shell/network and deploy/publish operations are prohibited.
- Full test suite must pass after the final applied patch.
- Artifact only; runner cannot commit, merge or approve.
- TaskSpec budget metadata is not an enforced USD cap; monitor provider usage independently.

### Claude CLI
- Local runner; host must remain powered on and authenticated.
- Dry-run first; clean isolated checkout; inspect queue and allowed tools.
- Current guide records a default per-run budget of USD 2 and up to 12 iterations; verify actual runner config before each use.
- Integrate shared TaskSpec and enforce path scope, clean worktree, retry/time ceilings and redacted logs before any unattended use.

### Rollback
Stop the process, retain logs, discard unreviewed patch, reset isolated worktree to last reviewed commit and rotate compromised credentials in the provider console.

## 6. Computer Vision deployment plan

1. Select task: classification, detection, segmentation, pose, tracking, OCR or gesture.
2. Define target camera, resolution, frame rate, lighting, device and latency budget.
3. Freeze dataset version and train/validation/test split; audit leakage, duplicates, label quality and class balance.
4. Record model, weights, preprocessing, precision, framework/runtime, hardware and exact versions.
5. Measure task quality (mAP/IoU/F1/precision/recall as appropriate).
6. Measure end-to-end throughput/FPS, p50/p95 latency, memory/VRAM, power where available, and dropped frames.
7. Compare PyTorch and deployment formats such as ONNX, TensorRT or OpenVINO using identical input and post-processing.
8. Package model, preprocessing, environment manifest, raw metrics and plots.
9. Deploy to staging, shadow/canary, compare against baseline, then promote only if all gates pass.

No baseline or live CV deployment is claimed until the results template contains reproducible measurements.

## 7. Roblox release plan

1. Create a GDD and acceptance tests; define server authority, persistence, progression and supported devices.
2. Use a private development experience and connect only trusted clients through the official Studio MCP server.
3. Start with read-only Studio inspection; grant only required per-game scopes.
4. Keep Luau source in Git; use Rojo and pinned toolchain versions.
5. Run format, lint, type checks, TestEZ/Lune and Rojo build in CI.
6. Test solo, multi-client, exploit attempts, remote validation, DataStore failures, reconnect and performance.
7. Publish to a private test place; review logs and playtest metrics.
8. Production publishing through Open Cloud/Studio requires explicit human approval and a tested rollback version.

Never place Roblox cookies or API keys in prompts. Do not trust client-side currency, inventory, rewards or purchase receipts. Headless Studio MCP is an optional experimental development path only: Roblox's December 2026 EAP is Windows/macOS-only, disables ChangeHistoryService undo, and lacks TeleportService, StudioTestService and DeviceEmulators. Keep the existing desktop Studio + MCP workflow as the default until the EAP is independently tested; use separate places/processes, Git checkpoints and place versioning. It is not a Linux CI runner or production publish service.

## 8. Steam/co-op release plan

1. Define lobby discovery separately from gameplay transport.
2. Specify party size, authority, relay/NAT behavior, reconnect, host loss and persistence.
3. Test latency, jitter, packet loss, reconnect, invite/join, controller and Steam Deck behavior as applicable.
4. Use a separate Steam Playtest child App ID when partner access exists.
5. Build and sign artifacts in CI; preserve depot/build manifests.
6. Upload through SteamPipe only with human approval.
7. Publish after smoke tests, rollback plan and release checklist pass.

No Steamworks partner account, App ID, SteamPipe upload or public release integration is verified.

## 9. Observability and recovery

- Preserve task IDs, workflow run IDs, commit SHAs, artifact names, checksums and redacted logs.
- Record model/provider, token usage, latency, retries and spend where available.
- Convert recurring failures into regression tests and eval cases.
- Alert on missing artifacts, failed workflows, schema drift, checksum mismatch and stale deployment aliases.
- Define an owner and rollback action for every production workflow.
- Never interpret absence of an error log as proof of success.

## 10. Immediate execution order

1. Merge and deploy the portal redesign only after CI and Preview inspection.
2. Verify first scheduled collector → review artifact handoff.
3. Execute one bounded hosted OpenAI coding task and inspect its artifact.
4. Harden Claude runner under the shared task contract.
5. Establish first reproducible CV baseline.
6. Expand Roblox and Steam only when isolated test environments and platform permissions are available.
