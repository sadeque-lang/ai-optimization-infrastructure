#!/usr/bin/env python3
"""Delete remote branches proven merged into main, including squash-merged PR heads.

Manual runs default to dry-run. Automatic runs may apply cleanup only after
checking main ancestry or an exact match to a merged PR's recorded head SHA.
Open PR heads and all protected refs are always excluded.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


PROTECTED_BRANCHES = {"main", "gh-pages", "production", "staging"}


def select_merged_branches(
    refs: list[str],
    base_ref: str,
    open_pr_heads: set[str],
    protected: set[str] | None = None,
    *,
    ancestry_refs: set[str] | None = None,
    merged_pr_heads: dict[str, set[str]] | None = None,
    ref_shas: dict[str, str] | None = None,
) -> list[str]:
    protected = protected or PROTECTED_BRANCHES
    ancestry_refs = ancestry_refs or set()
    merged_pr_heads = merged_pr_heads or {}
    ref_shas = ref_shas or {}
    selected: set[str] = set()
    for ref in refs:
        if not ref.startswith("origin/") or ref in {base_ref, "origin/HEAD"}:
            continue
        branch = ref.removeprefix("origin/")
        if branch in protected or branch in open_pr_heads:
            continue
        tip_sha = ref_shas.get(ref)
        reachable_from_main = ref in ancestry_refs
        exact_merged_pr_head = bool(tip_sha and tip_sha in merged_pr_heads.get(branch, set()))
        if reachable_from_main or exact_merged_pr_head:
            selected.add(branch)
    return sorted(selected)


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        check=check,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main")
    parser.add_argument("--open-prs-file", required=True)
    parser.add_argument("--merged-prs-file", required=True)
    parser.add_argument("--protected-branches-file")
    parser.add_argument("--apply", action="store_true", help="Actually delete eligible remote refs")
    args = parser.parse_args()

    open_prs_path = Path(args.open_prs_file)
    merged_prs_path = Path(args.merged_prs_file)
    if not open_prs_path.is_file():
        parser.error(f"open PR head list does not exist: {open_prs_path}")
    if not merged_prs_path.is_file():
        parser.error(f"merged PR head list does not exist: {merged_prs_path}")
    open_heads = {
        line.strip() for line in open_prs_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    merged_prs = json.loads(merged_prs_path.read_text(encoding="utf-8"))
    merged_pr_heads: dict[str, set[str]] = {}
    for pr in merged_prs:
        branch = pr.get("headRefName")
        sha = pr.get("headRefOid")
        if branch and sha:
            merged_pr_heads.setdefault(branch, set()).add(sha)

    protected = set(PROTECTED_BRANCHES)
    if args.protected_branches_file:
        protected.update(
            line.strip() for line in Path(args.protected_branches_file).read_text(encoding="utf-8").splitlines()
            if line.strip()
        )

    all_result = git(
        "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/remotes/origin",
    )
    refs: list[str] = []
    ref_shas: dict[str, str] = {}
    for line in all_result.stdout.splitlines():
        ref, _, sha = line.partition(" ")
        if ref:
            refs.append(ref)
            ref_shas[ref] = sha.strip()

    ancestry_result = git(
        "for-each-ref", "--merged", args.base,
        "--format=%(refname:short)", "refs/remotes/origin",
    )
    ancestry_refs = set(ancestry_result.stdout.splitlines())
    candidates = select_merged_branches(
        refs, args.base, open_heads, protected,
        ancestry_refs=ancestry_refs,
        merged_pr_heads=merged_pr_heads,
        ref_shas=ref_shas,
    )

    if not candidates:
        print(f"No merged remote branches eligible for cleanup. Preserved {len(refs)} remote refs.")
        return 0

    mode = "DELETE" if args.apply else "DRY RUN"
    print(f"{mode}: {len(candidates)} proven-merged remote branch(es) eligible:")
    for branch in candidates:
        print(f" - {branch}")

    preserved = len(refs) - len(candidates) - (1 if f"origin/{args.base.removeprefix('origin/')}" in refs else 0)
    print(f"Preserving {max(0, preserved)} other remote refs (unmerged, open-PR, protected, or unmatched PR head).")

    if not args.apply:
        print("No refs changed. Re-run with --apply to delete these proven-merged branches.")
        return 0

    failures: list[str] = []
    for branch in candidates:
        result = git("push", "origin", "--delete", branch, check=False)
        if result.returncode:
            failures.append(branch)
            print(f"FAILED: {branch}: {result.stderr.strip()}")
        else:
            print(f"DELETED: {branch}")

    if failures:
        print(f"Cleanup incomplete; {len(failures)} branch(es) could not be deleted.")
        return 1
    print(f"Cleanup complete: deleted {len(candidates)} proven-merged branch(es).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
