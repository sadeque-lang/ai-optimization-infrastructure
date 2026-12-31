import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from tools.compact_project_context import MASTER_NAME, SOURCE_FILES, update


class ContextCompactionTests(unittest.TestCase):
    def make_repo(self, root: Path) -> None:
        for index, relative in enumerate(SOURCE_FILES):
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                f"# Source {index}\n\n## Mission\nMission text {index}.\n\n"
                f"## Existing implementation map\nStatus {index}.\n",
                encoding="utf-8",
            )
        (root / MASTER_NAME).write_text(
            "# Unified master\n\nOperator notes stay intact.\n\n"
            "<!-- AUTO-CONTEXT:BEGIN -->\n<!-- AUTO-CONTEXT:END -->\n",
            encoding="utf-8",
        )

    def test_compacts_once_archives_original_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repo(root)
            fixed = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
            self.assertTrue(update(root, now=fixed, commit_sha="abc123"))
            output = (root / MASTER_NAME).read_text(encoding="utf-8")
            self.assertNotIn("Operator notes stay intact.", output)
            self.assertIn("Unified Master Context", output)
            self.assertIn("Input SHA-256:", output)
            self.assertFalse(update(root, now=fixed, commit_sha="abc123"))
            backups = list((root / "backups" / "master-context").glob("*.md"))
            self.assertEqual(len(backups), 1)
            self.assertIn("Operator notes stay intact.", backups[0].read_text(encoding="utf-8"))

    def test_backup_rotation_keeps_latest_five(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repo(root)
            backup_dir = root / "backups" / "master-context"
            backup_dir.mkdir(parents=True)
            for index in range(7):
                (backup_dir / f"master-context-20261231T00000{index}Z.md").write_text(
                    f"backup {index}", encoding="utf-8"
                )
            (root / SOURCE_FILES[0]).write_text("changed source", encoding="utf-8")
            fixed = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
            self.assertTrue(update(root, keep=5, now=fixed))
            backups = sorted(backup_dir.glob("master-context-*.md"))
            self.assertEqual(len(backups), 5)

    def test_noop_run_still_applies_lower_backup_retention(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repo(root)
            fixed = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
            self.assertTrue(update(root, now=fixed, commit_sha="abc123"))
            backup_dir = root / "backups" / "master-context"
            for index in range(3):
                (backup_dir / f"master-context-20200101T00000{index}Z.md").write_text(
                    f"old backup {index}", encoding="utf-8"
                )
            self.assertTrue(update(root, keep=2, now=fixed, commit_sha="abc123"))
            self.assertEqual(len(list(backup_dir.glob("master-context-*.md"))), 2)
            self.assertFalse(update(root, keep=2, now=fixed, commit_sha="abc123"))

    def test_workflow_skips_open_proposals_and_dispatches_quality(self) -> None:
        workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "context-compaction.yml").read_text(encoding="utf-8")
        self.assertIn("Skip if a compaction proposal is already open", workflow)
        self.assertIn("actions: write", workflow)
        self.assertIn("gh workflow run quality.yml --ref", workflow)
        self.assertIn('cron: "*/15 * * * *"', workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("gh pr create", workflow)
        self.assertIn("--limit 1000", workflow)
        self.assertIn("git ls-remote --heads origin", workflow)
        self.assertIn("matching_branch", workflow)
        self.assertIn("Source revision:", workflow)
        self.assertIn("$GITHUB_SHA", workflow)
        self.assertIn("GitHub Actions is not permitted to create pull requests", workflow)
        self.assertIn("GITHUB_STEP_SUMMARY", workflow)
        self.assertNotIn("git push origin main", workflow)
        self.assertNotIn("gh pr merge", workflow)

    def test_missing_source_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / MASTER_NAME).write_text("master", encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                update(root)


if __name__ == "__main__":
    unittest.main()
