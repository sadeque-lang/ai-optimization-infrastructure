import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from tools.compact_project_context import (LEGACY_ORIGINAL_BACKUP_NAME, MASTER_NAME, ORIGINAL_BACKUP_NAME, SOURCE_FILES, compact_excerpt, current_status_excerpt, historical_audit_excerpt, rewrite_root_relative_links, update)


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
        original = "# Unified master\n\nOperator notes stay intact.\n\n<!-- AUTO-CONTEXT:BEGIN -->\n<!-- AUTO-CONTEXT:END -->\n"
        (root / MASTER_NAME).write_text(original, encoding="utf-8")
        backup_dir = root / "backups" / "master-context"
        backup_dir.mkdir(parents=True, exist_ok=True)
        (backup_dir / ORIGINAL_BACKUP_NAME).write_text(original, encoding="utf-8")

    def test_compacts_once_archives_original_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repo(root)
            fixed = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
            self.assertTrue(update(root, now=fixed, commit_sha="abc123"))
            output = (root / MASTER_NAME).read_text(encoding="utf-8")
            self.assertNotIn("Operator notes stay intact.", output)
            self.assertIn("Unified Master Context", output)
            self.assertNotIn("## Mission\n## Mission", output)
            self.assertIn("Input SHA-256:", output)
            self.assertFalse(update(root, now=fixed, commit_sha="abc123"))
            backup_dir = root / "backups" / "master-context"
            backups = list(backup_dir.glob("master-context-*.md"))
            self.assertEqual(len(backups), 1)
            self.assertIn("Operator notes stay intact.", (backup_dir / ORIGINAL_BACKUP_NAME).read_text(encoding="utf-8"))

    def test_backup_rotation_keeps_latest_five(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repo(root)
            backup_dir = root / "backups" / "master-context"
            backup_dir.mkdir(parents=True, exist_ok=True)
            for index in range(7):
                (backup_dir / f"master-context-20270101T00000{index}Z.md").write_text(
                    f"backup {index}", encoding="utf-8"
                )
            (root / SOURCE_FILES[0]).write_text("changed source", encoding="utf-8")
            fixed = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
            self.assertTrue(update(root, keep=5, now=fixed))
            backups = sorted(backup_dir.glob("master-context-*.md"))
            self.assertEqual(len(backups), 5)
            self.assertTrue((backup_dir / ORIGINAL_BACKUP_NAME).is_file())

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
            self.assertTrue((backup_dir / ORIGINAL_BACKUP_NAME).is_file())
            self.assertFalse(update(root, keep=2, now=fixed, commit_sha="abc123"))


    def test_legacy_original_is_copied_before_backup_rotation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repo(root)
            backup_dir = root / "backups" / "master-context"
            original = backup_dir / ORIGINAL_BACKUP_NAME
            original.unlink()
            legacy = backup_dir / LEGACY_ORIGINAL_BACKUP_NAME
            legacy.write_text("original full master", encoding="utf-8")
            for index in range(6):
                (backup_dir / f"master-context-20270101T00000{index}Z.md").write_text(
                    f"compact backup {index}", encoding="utf-8"
                )
            (root / SOURCE_FILES[0]).write_text("changed source for migration", encoding="utf-8")
            fixed = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
            self.assertTrue(update(root, keep=5, now=fixed))
            self.assertEqual(original.read_text(encoding="utf-8"), "original full master")
            self.assertFalse(legacy.exists())
            self.assertEqual(len(list(backup_dir.glob("master-context-*.md"))), 5)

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
        self.assertIn("branch_listing=", workflow)
        self.assertIn("failing closed to avoid duplicate proposals", workflow)
        self.assertIn("Unable to inspect existing compaction branch", workflow)
        self.assertIn('gh workflow run quality.yml --ref "$branch"', workflow)
        self.assertNotIn("git push origin main", workflow)
        self.assertNotIn("gh pr merge", workflow)



    def test_current_status_excerpt_prefers_maintained_section(self) -> None:
        history = (
            "## Old status\nOld stale statement: first scheduled handoff pending.\n\n"
            "## Current status (maintained)\nScheduled collection and review passed.\n\n"
            "## Archive\nOlder detail."
        )
        result = current_status_excerpt(history)
        self.assertIn("Scheduled collection and review passed.", result)
        self.assertNotIn("## Current status (maintained)", result)
        self.assertNotIn("first scheduled handoff pending", result)
        self.assertNotIn("Older detail.", result)

    def test_compact_excerpt_keeps_complete_lines(self) -> None:
        source = "\n".join(["first complete row", "second complete row", "third complete row", "fourth complete row", "fifth complete row"])
        result = compact_excerpt(source, 80)
        for line in result.splitlines():
            if line and not line.startswith("…"):
                self.assertIn(line, source.splitlines())
        self.assertNotIn("first complete r", result)

    def test_root_relative_links_are_rewritten_from_source_document(self) -> None:
        source = "[agent](../automation/SUBAGENT_INTEGRATION_OPTIONS.md) [ledger](../../data/research/source_verification_ledger.csv) [external](https://example.com/docs)"
        result = rewrite_root_relative_links(source, "docs/architecture/AI_OPTIMIZATION_MASTER_BUNDLE.md")
        self.assertIn("(docs/automation/SUBAGENT_INTEGRATION_OPTIONS.md)", result)
        self.assertIn("(data/research/source_verification_ledger.csv)", result)
        self.assertIn("(https://example.com/docs)", result)

    def test_audit_snapshot_is_labelled_historical(self) -> None:
        source = "**Current main snapshot after PR #45:** abc123"
        result = historical_audit_excerpt(source)
        self.assertIn("Historical main snapshot at audit time", result)
        self.assertNotIn("Current main snapshot", result)

    def test_missing_source_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / MASTER_NAME).write_text("master", encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                update(root)


if __name__ == "__main__":
    unittest.main()
