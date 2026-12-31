# Merged branch cleanup

## Policy

Keep `main` as the source of truth. Remove a remote branch only when its current tip is proven merged: either the tip is reachable from `origin/main`, or it exactly matches the head SHA of a merged pull request for that branch. The exact-SHA check handles squash merges without deleting a branch that advanced after its PR was merged.

The cleanup utility always excludes:
- `main`, `gh-pages`, `production`, `staging`, and every branch GitHub currently marks as protected;
- `origin/HEAD`;
- every branch currently used as the head of an open pull request;
- a merged PR branch whose current tip SHA differs from the PR's recorded head SHA;
- refs that are not under `origin/`.

Unmerged branches are never candidates. The workflow does not delete tags, commits, pull requests, or local branches on a developer machine.

## Automation

- Workflow: [Merged branch cleanup](../../.github/workflows/merged-branch-cleanup.yml)
- Runs in dry-run mode on relevant pull requests, after pushes to `main`, and weekly on Saturday 20:45 UTC (Sunday 02:45 Asia/Dhaka).
- Automatic push/scheduled runs apply the merged-only cleanup rule.
- Manual dispatch defaults to dry-run. Set `apply=true` only after reviewing the printed candidate list.
- GitHub Actions requires `contents: write` to remove remote refs and `pull-requests: read` to protect open PR heads. The workflow queries open PR heads, merged PR head SHAs and protected branch names on each run instead of relying only on a static list.

## Recovery and verification

Branch deletion removes a reference, not the commit object. If a deleted branch needs to be restored, use its known commit SHA from the PR or Actions history and recreate the branch from that SHA. Verify the branch tip is an ancestor of `main` before allowing automatic deletion.

The script prints each candidate and each deletion result. A failed deletion makes the job fail so that permission or protection issues remain visible.
