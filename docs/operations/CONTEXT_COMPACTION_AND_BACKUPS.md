# Context compaction and master backups

## Purpose

Keep the root `AI_Optimization_Infrastructure_Unified_Master.md` aligned with the repository without repeatedly pasting the entire project into an AI session. GitHub Actions is the execution engine; the Vercel site is a read-only navigation surface and must never hold a GitHub write token.

## Execution

- Workflow: [Context compaction and master backup](../../.github/workflows/context-compaction.yml)
- Cadence: weekly on Sunday at 21:00 UTC, plus manual dispatch and relevant pushes to `main`. This follows the Sunday topic-research collection window and avoids repeated idle runs.
- Manual entry: GitHub → Actions → Context compaction and master backup → Run workflow.
- Input: rolling compact-snapshot retention count (default 5); the permanent original full master is not counted.
- Inputs: architecture bundle, project history, repository audit, topic roadmap, adapter status, and Roblox/Steam/Computer Vision workstream docs.
- Output: root unified master file and `backups/master-context/`.

## Safety and idempotency

- The compactor uses deterministic extraction, complete-line excerpts and repository-root-relative Markdown links. It makes no model or network calls.
- A SHA-256 digest of all source documents plus the compactor implementation/version determines whether the master file needs an update.
- If the source digest is unchanged and backup retention is already satisfied, no file, backup, commit, or PR is created. If the requested retention is lower, stale backups are pruned and the deletion is proposed in a PR.
- The original full master is preserved permanently as backups/master-context/original-full-master.md. Before each changed compact master is replaced, the previous compact version is copied into a dated snapshot. The root file is regenerated as a shorter navigation/handoff snapshot from detailed versioned source documents. Keep durable operator notes in the detailed source documents, not in generated root output.
- The five newest dated compact snapshots are retained by default; the permanent original-full-master.md is excluded from rotation. A no-op run still enforces a lower requested rolling retention count and can therefore create a review PR containing compact-snapshot deletions. Git history remains the long-term audit trail.
- The workflow opens a PR and explicitly dispatches the repository quality workflow on that generated branch. It never merges the PR, writes directly to `main`, deploys the site, changes secrets, or bypasses branch rules.
- Workflow permissions are limited to repository contents, PR creation, and dispatching the repository quality workflow. After creating a PR with `GITHUB_TOKEN`, the workflow explicitly dispatches `quality.yml` against the generated branch rather than relying on a `pull_request` event from the token.
- If a compaction PR is already open, scheduled/manual runs skip before generating another branch or backup; merge or close the proposal to resume. If GitHub Actions is not allowed to create PRs in repository settings, the workflow will leave the pushed branch for manual PR creation and report the error.

## Restore

1. Open `backups/master-context/` and choose the dated snapshot.
2. Restore its content to the root unified master file on a feature branch.
3. Open a PR and pass the normal repository quality gate.
4. Merge only after review.

## Acceptance checks

- Unit tests verify idempotency, archival of the original full file, fail-closed behavior for missing source docs, and five rolling compact backups plus a permanent original-full-master backup.
- The first hosted run must create a reviewable PR, preserve the permanent original full master, and create a rolling compact snapshot.
- The next run with unchanged sources must produce no PR.
- After merge, confirm the live portal and the repository master link still work.
- Scheduled runs may be delayed by GitHub; weekly cadence is best-effort, not a real-time SLA.


## Editing policy

The root unified master file is generated output after the first hosted compaction. Update the detailed source documents (architecture bundle, project history, repository audit, roadmap and domain workstreams) instead of hand-editing the compact file. Each compaction archives the prior compact snapshot; the original full master remains in its permanent backup file. Restore a previous version from backups through a normal PR if needed.


## Current hosted verification — 1 January 2027

The main-branch compaction run [53026904989](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53026904989) successfully created review PR [#72](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/72) and explicitly dispatched repository quality CI. This confirms the repository Actions setting currently permits PR creation with `GITHUB_TOKEN`. Keep the fallback path for future permission changes, but do not describe PR creation as currently blocked.


## Latest verified end-to-end run — 1 January 2027

Topic collection run [53027876263](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027876263) completed successfully and uploaded the filtered discovery snapshot. Research review run [53027986777](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027986777) downloaded it, generated the review queue/candidate/task/manifest files, and uploaded artifact [18355577145](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53027986777/artifacts/18355577145). The 54 candidates remain unverified; proposed tasks have no allowed tools and require approval.


## Generator v3 verification — 1 January 2027

Main push run [53029021222](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53029021222) generated review PR [#75](https://github.com/sadeque-lang/ai-optimization-infrastructure/pull/75) using generator version 3. The generated root snapshot records source revision `dd821c3209ff1debce8c60f6e1f3bf839c0e0346`. The backup directory now contains the permanent `original-full-master.md` (28,496 bytes) plus five dated compact snapshots; the prior compact master was added as the newest dated snapshot. Repository quality was explicitly dispatched and passed; a push-triggered quality run is used to satisfy the required PR check.


## Generator v3 refresh — 1 January 2027

Main-branch compaction run [53029503230](https://github.com/sadeque-lang/ai-optimization-infrastructure/actions/runs/53029503230) ran on commit `5d8b6e46c3ad076ad25e4b53a657fe3b328676e0`. The source digest had not changed since the generator v3 snapshot at source revision `dd821c3209ff1debce8c60f6e1f3bf839c0e0346`, so this run applied rolling-backup retention only and removed the oldest dated compact snapshot. The branch retains the permanent original full master plus five dated compact snapshots. Repository quality was explicitly dispatched for this branch.


## Current-status extraction

The compact root master uses the explicit `## Current status (maintained)` block from `docs/operations/PROJECT_HISTORY_AND_AUDIT.md`, rather than taking an arbitrary tail of historical entries. Keep that block concise and current; older event details remain in the preceding dated history. The heading itself is omitted from the extracted body so the generated master has one unambiguous section heading.
