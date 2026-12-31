"""Tests for the deterministic research intelligence adapter."""
from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

from aiopt.automation.research import (
    build_follow_up_task,
    classify_topic,
    load_candidates,
    render_review_digest,
    write_review_bundle,
)


class ResearchAdapterTests(unittest.TestCase):
    def test_topic_classification_is_deterministic(self):
        self.assertEqual(classify_topic("Object detection with transformers"), "computer_vision")
        self.assertEqual(classify_topic("Roblox Luau round loop"), "roblox")
        self.assertEqual(classify_topic("Steamworks co-op session"), "steam")
        self.assertEqual(classify_topic("example/repo", "GitHub query: topic:coop"), "steam")
        self.assertEqual(classify_topic("example/repo", \"GitHub query: \\\"friendslop\\\"\"), "steam")
        self.assertEqual(classify_topic("GitHub Actions deployment workflow"), "platform")
        self.assertEqual(classify_topic("Efficient retrieval for language models"), "ai_research")

    def _database(self, path: Path):
        with sqlite3.connect(path) as db:
            db.execute("""CREATE TABLE items (
                url TEXT PRIMARY KEY, date_collected TEXT NOT NULL, batch TEXT,
                format TEXT, lane TEXT, tier INTEGER, score INTEGER, source TEXT,
                title TEXT, summary TEXT, signals TEXT
            )""")
            db.executemany(
                "INSERT INTO items VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                [
                    ("https://example.com/cv?utm_source=x", "2026-12-31", "b1", "Article",
                     "RSS", 2, 3, "Vision Lab", "Object detection benchmark",
                     "A benchmark summary", "metric signal"),
                    ("https://example.com/roblox", "2026-12-30", "b1", "Article",
                     "RSS", 3, 1, "Roblox Dev", "Roblox Luau update",
                     "A source snippet", "AI phrase"),
                ],
            )

    def test_loads_and_normalizes_source_records_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "research.sqlite3"
            self._database(path)
            items = load_candidates(path)
            self.assertEqual(len(items), 2)
            self.assertEqual(items[0].topic, "computer_vision")
            self.assertEqual(items[0].source_url, "https://example.com/cv")
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM items").fetchone()[0], 2)

    def test_rejects_missing_database_and_invalid_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                load_candidates(Path(tmp) / "missing.sqlite3")
            path = Path(tmp) / "db.sqlite3"
            self._database(path)
            with self.assertRaises(ValueError):
                load_candidates(path, 0)

    def test_digest_and_follow_up_task_preserve_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "research.sqlite3"
            self._database(path)
            items = load_candidates(path)
            digest = render_review_digest(items)
            self.assertIn("unverified discovery candidates", digest)
            self.assertIn("https://example.com/cv", digest)
            task = build_follow_up_task(items[0])
            self.assertEqual(task["source_url"], items[0].source_url)
            self.assertTrue(task["approval_required"])
            self.assertEqual(task["allowed_tools"], [])

    def test_writes_three_review_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "research.sqlite3"
            self._database(path)
            output = write_review_bundle(load_candidates(path), Path(tmp) / "out")
            self.assertTrue(Path(output["digest"]).is_file())
            self.assertTrue(Path(output["candidates"]).is_file())
            self.assertTrue(Path(output["tasks"]).is_file())


if __name__ == "__main__":
    unittest.main()
