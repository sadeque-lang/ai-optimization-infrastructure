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
            select_merged_branches(refs, "origin/main", set()),
            ["docs/merged", "feat/merged"],
        )

    def test_open_pr_heads_are_never_deleted(self):
        refs = ["origin/main", "origin/feature/open-pr", "origin/feature/merged"]
        self.assertEqual(
            select_merged_branches(refs, "origin/main", {"feature/open-pr"}),
            ["feature/merged"],
        )

    def test_protected_branches_are_never_deleted(self):
        refs = ["origin/main", "origin/gh-pages", "origin/production", "origin/release"]
        self.assertEqual(
            select_merged_branches(
                refs, "origin/main", set(), {"main", "gh-pages", "production"}
            ),
            ["release"],
        )

    def test_manual_default_is_dry_run(self):
        with tempfile.TemporaryDirectory() as directory:
            open_prs = Path(directory) / "open-pr-heads.txt"
            open_prs.write_text("", encoding="utf-8")
            refs = subprocess.CompletedProcess(
                ["git"], 0, "origin/main\\norigin/feature/merged\\n", ""
            )
            with patch.object(cleanup, "git", return_value=refs) as git_call:
                with patch("sys.argv", ["cleanup", "--open-prs-file", str(open_prs)]):
                    self.assertEqual(cleanup.main(), 0)
                self.assertEqual(git_call.call_count, 1)
                self.assertEqual(git_call.call_args.args[0], "for-each-ref")

    def test_non_remote_refs_are_ignored(self):
        refs = ["refs/heads/local", "upstream/branch", "origin/feature"]
        self.assertEqual(
            select_merged_branches(refs, "origin/main", set()),
            ["feature"],
        )


if __name__ == "__main__":
    unittest.main()
