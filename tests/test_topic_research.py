import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from aiopt import topic_research_collector as topic
from aiopt.automation.research import classify_topic


class TopicResearchTests(unittest.TestCase):
    def test_config_has_separate_roblox_and_steam_batches(self):
        path = Path(__file__).resolve().parents[1] / "config.topic_research.json"
        config = json.loads(path.read_text(encoding="utf-8"))
        batches = config["github"]["queries_by_batch"]
        self.assertIn("Roblox and Luau", batches)
        self.assertIn("Steam and co-op", batches)
        queries = [q for values in batches.values() for q in values]
        self.assertFalse(any(" OR " in q for q in queries))
        self.assertFalse(config["blogs"]["enabled"])
        self.assertFalse(config["arxiv"]["enabled"])

    def test_topic_lane_does_not_require_ai_keyword(self):
        item = {
            "batch": "Roblox and Luau",
            "format": "Repo",
            "lane": "GitHub Search",
            "source": "example/obby",
            "title": "example/obby",
            "url": "https://github.com/example/obby",
            "summary": "A Roblox obstacle course built with Luau",
        }
        config = {
            "github": {"enabled": True, "queries_by_batch": {"Roblox and Luau": ["topic:roblox"]}},
            "filters": {"min_evidence_tier": 3, "require_ai_relevance": True, "blocked_domains": []},
            "output": {},
        }
        with tempfile.TemporaryDirectory() as tmp:
            config["output"] = {
                "sqlite_path": str(Path(tmp) / "research.sqlite3"),
                "csv_path": str(Path(tmp) / "research.csv"),
                "weekly_digest_path": str(Path(tmp) / "digest.md"),
            }
            with patch.object(topic, "collect", return_value=[item]):
                discovered, inserted = topic.run(config)
            self.assertEqual((discovered, inserted), (1, 1))
            self.assertTrue((Path(tmp) / "research.csv").exists())
            self.assertIn("example/obby", (Path(tmp) / "digest.md").read_text(encoding="utf-8"))

    def test_query_provenance_routes_topic_candidates(self):
        self.assertEqual(classify_topic("example/game", "GitHub query: topic:roblox"), "roblox")
        self.assertEqual(classify_topic("example/game", "GitHub query: topic:steamworks"), "steam")

    def test_dry_run_does_not_write_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = {
                "github": {"enabled": True, "queries_by_batch": {"Steam and co-op": ["topic:multiplayer"]}},
                "output": {"sqlite_path": str(Path(tmp) / "db.sqlite")},
            }
            with patch.object(topic, "collect", return_value=[{"title": "test"}]):
                self.assertEqual(topic.run(config, dry_run=True), (1, 0))
            self.assertFalse((Path(tmp) / "db.sqlite").exists())

    def test_empty_query_configuration_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "requires enabled GitHub queries"):
            topic.run({"github": {"enabled": True, "queries_by_batch": {}}})


if __name__ == "__main__":
    unittest.main()
