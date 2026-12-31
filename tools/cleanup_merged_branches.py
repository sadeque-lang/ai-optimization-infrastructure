#!/usr/bin/env python3
"""Delete only remote branches whose tips are already merged into the base branch.

Manual runs default to dry-run. The workflow opts into --apply only for pushes to
main and the scheduled maintenance run. Open PR heads and protected refs are
always excluded, even when their commits are ancestors of main.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


PROTECTED_BRANCHES = {"main", "gh-pages", "production", "staging"}


def select_merged_branches(
    refs: list[str],
    base_ref: str,
    open_pr_heads: set[str],
    protected: set[str] | None = None,
) -> list[str]:
    protected = protected or PROTECTED_BRANCHES
    selected: set[str] = set()
    for ref in refs:
        if not ref.startswith("origin/") or ref in {base_ref, "origin/HEAD"}:
            continue
        branch = ref.removeprefix("origin/")
        if branch in protected or branch in open_pr_heads:
            continue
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
    parser.add_argument("--protected-branches-file")
    parser.add_argument("--apply", action="store_true", help="Actually delete eligible remote refs")
    args = parser.parse_args()

    open_prs_path = Path(args.open_prs_file)
    if not open_prs_path.is_file():
        parser.error(f"open PR head list does not exist: {open_prs_path}")
    open_heads = {
        line.strip() for line in open_prs_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }

    refs_result = git(
        "for-each-ref", "--merged", args.base,
        "--format=%(refname:short)", "refs/remotes/origin",
    )
    refs = refs_result.stdout.splitlines()
    protected = set(PROTECTED_BRANCHES)
    if args.protected_branches_file:
        protected.update(
            line.strip() for line in Path(args.protected_branches_file).read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    candidates = select_merged_branches(refs, args.base, open_heads, protected)

    if not candidates:
        print("No merged remote branches eligible for cleanup.")
        return 0

    mode = "DELETE" if args.apply else "DRY RUN"
    print(f"{mode}: {len(candidates)} merged remote branch(es) eligible:")
    for branch in candidates:
        print(f" - {branch}")

    if not args.apply:
        print("No refs changed. Re-run with --apply to delete these merged branches.")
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
    print(f"Cleanup complete: deleted {len(candidates)} merged branch(es).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
