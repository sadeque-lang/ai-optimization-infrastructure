# Operations Runbook

**Last reconciled:** 2027-01-02  
This runbook describes how to operate the repository safely. It does not imply that every workflow is continuously running.

## 1. Before any run

1. Confirm the branch and working tree.
2. Read `AGENTS.md` and the domain-specific document.
3. Check the exact workflow file and its permissions.
4. Use dry-run or tests before network/API execution.
5. Confirm the task is bounded and non-destructive.
6. Never place secrets in task text, source files, logs or artifacts.

## 2. Local Python collector

Requirements: Python 3.10+ (the hosted workflows currently use Python 3.12).

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1

python -m pip install -e .
python -m unittest discover -s tests -v
python -m json.tool config.json > /dev/null
aiopt-collect --config config.json --dry-run --verbose
```

For an actual local collection, omit `--dry-run`. The collector accesses public sources; network errors are logged and individual adapters may fail independently. Use conservative request limits. Do not run overlapping jobs against the same SQLite state file.

### Hosted collector
- Workflow: `.github/workflows/nightly-collector.yml`.
- Schedule: `0 20 * * *` UTC (02:00 Asia/Dhaka).
- Manual inputs: minimum evidence tier (1 strictest to 3 broadest) and optional weekly digest.
- Permissions: `contents: read`.
- Output: Actions artifact containing `data/research.csv`, `data/research.sqlite3` and `reports/`.
- No generated-data commit/push is performed.

To verify a schedule, inspect the Actions run event and confirm `event=schedule`. A manual dispatch or branch-scoped run does not prove the scheduled trigger.

### Dependency updates
- Dependabot runs weekly for pip and GitHub Actions.
- Automatic major-version updates are disabled; major upgrades require a separate compatibility/migration PR and explicit review. Minor/patch proposals are weekly, carry no labels unless those labels are created in the repository, and still require normal CI and human merge approval. The first compatible action minor update (`actions/download-artifact` v4.3.0) passed CI and merged; invalid optional labels were removed.

### Context compaction
- Workflow: `.github/workflows/context-compaction.yml`.
- Schedule: Sunday 21:00 UTC; relevant documentation pushes and manual dispatch also trigger it.
- The workflow creates a review PR only; it does not merge or deploy. Keep the permanent original master and five rolling snapshots.

## 3. Quality checks

```bash
python -m compileall -q src run_collector.py
PYTHONPATH=src python -m unittest discover -s tests -v
python -m json.tool config.json > /dev/null
```

Run these before opening a PR. The quality workflow repeats the checks on push and pull request. Domain workflows may have additional checks.

## 4. OpenAI runner

The hosted runner is manual-only. In GitHub Actions, select **OpenAI bounded repository runner**, choose the intended branch and enter one narrow task. The workflow uses the `OPENAI_API_KEY` Actions secret; never paste the key into the input.

Current boundaries:
- read-only GitHub token;
- bounded allowlisted tools and fixed checks;
- patch/status artifact, no auto-commit or merge;
- 30-minute job timeout and token/tool/turn ceilings documented in the runner guide;
- API token ceiling is not a monetary spend cap.

After a run:
1. Confirm workflow conclusion and model/tool-call status.
2. Download the patch/status artifact.
3. Inspect all paths and hunks.
4. Run tests independently.
5. Reject credential, workflow, dependency-policy or unrelated changes.
6. Apply only after human review.

Current verified evidence is a one-off authentication and `read_file` tool-call smoke that made no code change. A full bounded coding task through the official manual workflow remains pending.

## 5. Claude local queue runner

Follow [Overnight runner](../automation/OVERNIGHT_RUNNER.md). It requires a powered-on machine with Claude CLI installed/authenticated. First run `--dry-run`. Check the configured run count, per-run budget and timeout. Do not assume it persists in GitHub or after a local process is stopped.

## 6. Roblox template CI

Workflow: `.github/workflows/roblox-quality.yml`.

- Triggered by template-path changes, pull requests and manual dispatch.
- Installs the pinned Rokit toolchain.
- Validates `default.project.json`.
- Builds `build/RobloxStarter.rbxl` with Rojo and uploads it as an artifact.
- Does not publish to Roblox.

For runtime behavior, open the project in Studio and test the actual game. Include DataStore, remotes, server authority, respawn, disconnect/reconnect, replication and low-end device coverage where relevant. A successful template build is not a runtime test.

## 7. Creator video research intake

- Queue sources in `data/research/social_video_sources.csv` and record provenance in `data/research/source_verification_ledger.csv`.
- Use public post URLs, official export/API access where available, or media files supplied by the user. Do not automate Instagram login, reuse cookies or bypass access controls.
- Preserve original media and SHA-256; record acquisition rights and metadata before processing.
- Extract timestamped speech, bounded keyframes and OCR text; keep uncertainty and timecodes.
- Separate creator statements, visible demonstrations, commenter speculation and independently verified claims. Cross-check tools, versions, pricing, package policies and licenses against primary sources.
- Keep raw media local by default; do not upload or redistribute copyrighted videos without permission. No Instagram collector is implemented.
- Current example: [Aiden Johnston source review](../research/INSTAGRAM_AIDENDJOHNSTON_REVIEW_2027-01-01.md) is metadata-only because the video could not be retrieved. It is not a full-account review.

## 8. Computer Vision experiments

Before training or evaluation:
- confirm dataset rights, consent and provenance;
- create stable train/validation/test splits;
- pin model weights and software versions;
- profile decode, preprocessing, inference, postprocessing and render separately;
- record quality, p50/p95 latency, FPS, memory and failure cases;
- keep raw video local by default.

Do not start GPU/paid compute without explicit approval. A research roster entry is not a trained model or benchmark.

## 9. Steam/co-op project checks

Before a Steam integration:
- obtain and verify the project's App ID and partner access;
- choose lobby discovery and gameplay transport separately;
- test host migration/loss, reconnect, NAT, packet loss and version mismatch;
- use a separate Steam Playtest child App ID for gated external testing where appropriate;
- verify build, store assets, licenses, age ratings, privacy and release checklist.

No Steamworks partner or SteamPipe integration is currently documented as configured. Do not upload or publish without explicit approval.

## 10. Hugging Face and cloud compute

The Hugging Face integration document records account/registry discovery and caveats. It does not establish a running VM. GitHub Actions jobs are ephemeral. A previous HF Jobs attempt returned HTTP 402 and no job was created. Recheck current account/plan, hardware availability, billing and job limits before any future attempt. Paid compute requires explicit approval.

## 11. Troubleshooting

| Symptom | Likely cause | Safe response |
|---|---|---|
| Collector feed parse warning | Malformed/nonstandard RSS or Atom | Keep failure isolated; inspect sanitized feed; do not disable unrelated adapters |
| GitHub search 422/rate limit | Query syntax or rate limit | Use single-topic queries, inspect response and respect Retry-After |
| Empty collection | Filters too strict, no new URLs, or upstream source failure | Inspect per-adapter logs and config; do not infer that sources are empty |
| Duplicate rows | Canonicalization mismatch or old state DB | Preserve a backup; inspect URL normalization before resetting state |
| Runner model not found | Model identifier/access mismatch | Check configured model availability and provider response; never paste API key into logs |
| OpenAI artifact empty | Task was read-only or no patch passed validation | Review status and logs; smoke success is not code-change success |
| Roblox build fails | Toolchain/project mapping error | Re-run pinned tool install, validate project JSON and inspect Rojo mapping |
| Scheduled workflow not visible | Trigger has not fired or workflow was not enabled on default branch | Inspect Actions events and default-branch workflow; do not infer schedule success from a manual run |

## 12. Incident and rollback

- Stop the affected workflow or local process.
- Revoke exposed credentials at the provider; replace through the secret manager only.
- Preserve run IDs, artifacts and commit SHA for diagnosis.
- Revert only the smallest reviewed commit/PR; do not force-push shared branches.
- Re-run quality and relevant domain checks after rollback.
- Record the incident and verification result in the execution log.

## 13. Change management

Every substantial change should include:
- scope and risk statement;
- source/evidence links;
- tests and observed results;
- updated documentation and status;
- no unrelated generated data;
- PR review and CI pass.

Do not change branch protection, account permissions, paid infrastructure, release settings or destructive operations without explicit approval.
