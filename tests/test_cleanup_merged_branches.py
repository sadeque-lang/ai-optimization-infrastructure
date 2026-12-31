import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import cleanup_merged_branches as cleanup
from tools.cleanup_merged_branches import select_merged_branches


class MergedBranchCleanupTests(unittest.TestCase):
    def test_only_merged_remote_refs_are_candidates(self):
        refs = [
            "origin/main",
            "origin/HEAD",
            "origin/feat/merged",
            "origin/docs/merged",
        ]
        self.assertEqual(
            select_merged_branches(
                refs, "origin/main", set(),
                ancestry_refs={"origin/feat/merged", "origin/docs/merged"},
            ),
            ["docs/merged", "feat/merged"],
        )

    def test_open_pr_heads_are_never_deleted(self):
        refs = ["origin/main", "origin/feature/open-pr", "origin/feature/merged"]
        self.assertEqual(
            select_merged_branches(
                refs, "origin/main", {"feature/open-pr"},
                ancestry_refs={"origin/feature/open-pr", "origin/feature/merged"},
            ),
            ["feature/merged"],
        )

    def test_protected_branches_are_never_deleted(self):
        refs = ["origin/main", "origin/gh-pages", "origin/production", "origin/release"]
        self.assertEqual(
            select_merged_branches(
                refs, "origin/main", set(), {"main", "gh-pages", "production"},
                ancestry_refs=set(refs),
            ),
            ["release"],
        )

    def test_squash_merged_branch_requires_exact_merged_pr_head_sha(self):
        refs = ["origin/feature/squash-merged", "origin/feature/advanced-after-merge"]
        merged = {"feature/squash-merged": {"abc123"}, "feature/advanced-after-merge": {"old456"}}
        shas = {
            "origin/feature/squash-merged": "abc123",
            "origin/feature/advanced-after-merge": "new789",
        }
        self.assertEqual(
            select_merged_branches(
                refs, "origin/main", set(),
                merged_pr_heads=merged, ref_shas=shas,
            ),
            ["feature/squash-merged"],
        )

    def test_manual_default_is_dry_run(self):
        with tempfile.TemporaryDirectory() as directory:
            open_prs = Path(directory) / "open-pr-heads.txt"
            open_prs.write_text("", encoding="utf-8")
            merged_prs = Path(directory) / "merged-pr-heads.json"
            merged_prs.write_text(
                '[{"headRefName":"feature/merged","headRefOid":"abc123"}]',
                encoding="utf-8",
            )
            all_refs = subprocess.CompletedProcess(
                ["git"], 0,
                "origin/main deadbeef\norigin/feature/merged abc123\n", "",
            )
            ancestry_refs = subprocess.CompletedProcess(["git"], 0, "origin/main\n", "")
            with patch.object(cleanup, "git", side_effect=[all_refs, ancestry_refs]) as git_call:
                with patch(
                    "sys.argv",
                    ["cleanup", "--open-prs-file", str(open_prs), "--merged-prs-file", str(merged_prs)],
                ):
                    self.assertEqual(cleanup.main(), 0)
                self.assertEqual(git_call.call_count, 2)
                self.assertEqual(git_call.call_args_list[1].args[0], "for-each-ref")
                self.assertIn("--merged", git_call.call_args_list[1].args)

    def test_non_remote_refs_are_ignored(self):
        refs = ["refs/heads/local", "upstream/branch", "origin/feature"]
        self.assertEqual(
            select_merged_branches(
                refs, "origin/main", set(), ancestry_refs={"origin/feature"}
            ),
            ["feature"],
        )


if __name__ == "__main__":
    unittest.main()
