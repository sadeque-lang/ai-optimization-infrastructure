"""CLI tests for the collector-to-review adapter handoff."""
from __future__ import annotations

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from tools.research_review_adapter import main


class ResearchReviewCliTests(unittest.TestCase):
    def test_cli_writes_review_bundle_and_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            database = root / "research.sqlite3"
            with sqlite3.connect(database) as db:
                db.execute("""CREATE TABLE items (
                    url TEXT PRIMARY KEY, date_collected TEXT NOT NULL, batch TEXT,
                    format TEXT, lane TEXT, tier INTEGER, score INTEGER, source TEXT,
                    title TEXT, summary TEXT, signals TEXT
                )""")
                db.execute(
                    "INSERT INTO items VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                    ("https://example.org/object-detection", "2026-12-31", "b1",
                     "Article", "RSS", 2, 3, "Vision Lab",
                     "Object detection benchmark", "Snippet", "metric signal"),
                )
            output = root / "out"
            self.assertEqual(main(["--database", str(database), "--output-dir", str(output)]), 0)
            self.assertTrue((output / "research_review_queue.md").is_file())
            self.assertTrue((output / "research_candidates.json").is_file())
            self.assertTrue((output / "proposed_review_tasks.jsonl").is_file())
            manifest = json.loads((output / "run_manifest.json").read_text())
            self.assertTrue(manifest["source_database_sha256"])
            self.assertIn("digest", manifest["output_sha256"])
            records = json.loads((output / "research_candidates.json").read_text())
            self.assertEqual(records[0]["review_status"], "candidate_unverified")
            with sqlite3.connect(database) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM items").fetchone()[0], 1)

    def test_cli_rejects_non_positive_limit(self):
        with self.assertRaises(SystemExit):
            main(["--database", "missing.sqlite3", "--limit", "0"])


if __name__ == "__main__":
    unittest.main()
