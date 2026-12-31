import unittest

from tools.cleanup_merged_branches import select_merged_branches


class MergedBranchCleanupTests(unittest.TestCase):
    def test_only_merged_remote_refs_are_candidates(self):
        refs = [
            "origin/main",
            "origin/HEAD",
            "origin/feat/merged",
            "origin/docs/merged",
            "origin/feat/unmerged",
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

    def test_workflow_keeps_manual_dispatch_dry_run_by_default(self):
        from pathlib import Path

        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github" / "workflows" / "merged-branch-cleanup.yml").read_text(encoding="utf-8")
        script = (root / "tools" / "cleanup_merged_branches.py").read_text(encoding="utf-8")
        self.assertIn("default: false", workflow)
        self.assertIn('EVENT_NAME' + ' == "push" || "$EVENT_NAME" == "schedule"', workflow)
        self.assertIn("gh pr list --state open", workflow)
        self.assertIn('"--merged"', script)

    def test_non_remote_refs_are_ignored(self):
        refs = ["refs/heads/local", "upstream/branch", "origin/feature"]
        self.assertEqual(
            select_merged_branches(refs, "origin/main", set()),
            ["feature"],
        )


if __name__ == "__main__":
    unittest.main()
