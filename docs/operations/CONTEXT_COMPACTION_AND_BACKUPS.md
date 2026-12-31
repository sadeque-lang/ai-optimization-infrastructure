# Context compaction and master backups

## Purpose

Keep the root `AI_Optimization_Infrastructure_Unified_Master.md` aligned with the repository without repeatedly pasting the entire project into an AI session. GitHub Actions is the execution engine; the Vercel site is a read-only navigation surface and must never hold a GitHub write token.

## Execution

- Workflow: [Context compaction and master backup](../../.github/workflows/context-compaction.yml)
- Cadence: every 15 minutes, plus manual dispatch and relevant pushes to `main`.
- Manual entry: GitHub → Actions → Context compaction and master backup → Run workflow.
- Inputs: backup retention count (default 5).
- Inputs: architecture bundle, project history, repository audit, topic roadmap, adapter status, and Roblox/Steam/Computer Vision workstream docs.
- Output: root unified master file and `backups/master-context/`.

## Safety and idempotency

- The compactor uses deterministic extraction and bounded excerpts. It makes no model or network calls.
- A SHA-256 digest of all source documents determines whether the master file needs an update.
- If the source digest is unchanged and backup retention is already satisfied, no file, backup, commit, or PR is created. If the requested retention is lower, stale backups are pruned and the deletion is proposed in a PR.
- Before a changed master file is compacted and replaced, the previous full version is copied into the backup directory. The root file is then regenerated as a shorter navigation/handoff snapshot from detailed versioned source documents. The previous full content is preserved only in the dated backup and Git history; it is not retained in the compact root file. Keep durable operator notes in the detailed source documents, not in generated root output.
- Only the five newest backups are retained by default. A no-op run still enforces a lower requested retention count and can therefore create a review PR containing backup deletions. Git history remains the long-term audit trail.
- The workflow opens a PR and explicitly dispatches the repository quality workflow on that generated branch. It never merges the PR, writes directly to `main`, deploys the site, changes secrets, or bypasses branch rules.
- Workflow permissions are limited to repository contents, PR creation, and dispatching the repository quality workflow. After creating a PR with `GITHUB_TOKEN`, the workflow explicitly dispatches `quality.yml` against the generated branch rather than relying on a `pull_request` event from the token.
- If a compaction PR is already open, scheduled/manual runs skip before generating another branch or backup; merge or close the proposal to resume. If GitHub Actions is not allowed to create PRs in repository settings, the workflow will leave the pushed branch for manual PR creation and report the error.

## Restore

1. Open `backups/master-context/` and choose the dated snapshot.
2. Restore its content to the root unified master file on a feature branch.
3. Open a PR and pass the normal repository quality gate.
4. Merge only after review.

## Acceptance checks

- Unit tests verify idempotency, archival of the original full file, fail-closed behavior for missing source docs, and five-file backup rotation.
- The first hosted run must create a reviewable PR and a backup.
- The next run with unchanged sources must produce no PR.
- After merge, confirm the live portal and the repository master link still work.
- Scheduled runs may be delayed by GitHub; the 15-minute cadence is best-effort, not a real-time SLA.


## Editing policy

The root unified master file is generated output after the first hosted compaction. Update the detailed source documents (architecture bundle, project history, repository audit, roadmap and domain workstreams) instead of hand-editing the compact file. Each compaction archives the prior full file first. Restore a previous version from backups through a normal PR if needed.


## Automatic PR permission fallback

The workflow needs the repository setting **Allow GitHub Actions to create and approve pull requests** enabled under Settings → Actions → General → Workflow permissions to create PRs with GITHUB_TOKEN. If this setting is disabled, the workflow still pushes a review branch and reports a manual compare link in the Actions summary instead of failing. A later run detects an unmerged numeric context branch with no open PR and skips, preventing repeated backup/branch creation. Open or merge the pending PR (or delete the abandoned branch) before the next compaction cycle. The push-triggered quality workflow still validates the branch independently.
