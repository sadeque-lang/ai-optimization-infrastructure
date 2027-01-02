import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from aiopt import topic_research as topic
from aiopt.collector import collect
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


    def test_topic_filter_excludes_executor_job_and_account_automation_noise(self):
        items = [
            {"title": "Roblox Luau script executor", "summary": "keyless executor for Roblox"},
            {"title": "2027 internship board", "summary": "student jobs and internships"},
            {"title": "Steam game idler", "summary": "trading card farming and playtime sync"},
            {"title": "Flare Executor Keyless", "summary": "Roblox script executor"},
            {"title": "Brookhaven Script Free", "summary": "money rewards and anti-AFK tools"},
            {"title": "Rivals Aim Trainer Script", "summary": "silent aim and tracking cheat"},
            {"title": "GTA VI ModsMenu", "summary": "mods menu for GTA VI"},
            {"title": "Roblox userscripts", "summary": "browser userscripts for catalog"},
            {"title": "Godot co-op starter", "summary": "Steam multiplayer lobby template"},
            {"title": "Roblox Studio two-way sync", "summary": "Rojo workflow and automated playtests"},
        ]
        accepted, rejected = topic.filter_topic_candidates(items)
        self.assertEqual(
            [item["title"] for item in accepted],
            ["Godot co-op starter", "Roblox Studio two-way sync"],
        )
        self.assertEqual(len(rejected), 8)

    def test_run_stores_only_filtered_topic_candidates(self):
        good = {
            "batch": "Steam and co-op", "format": "Repo", "lane": "GitHub Search",
            "source": "example/godot-coop", "title": "example/godot-coop",
            "url": "https://github.com/example/godot-coop",
            "summary": "Godot co-op game with Steam multiplayer",
        }
        bad = {
            "batch": "Roblox and Luau", "format": "Repo", "lane": "GitHub Search",
            "source": "example/roblox-executor", "title": "Roblox Luau executor",
            "url": "https://github.com/example/roblox-executor",
            "summary": "Keyless script executor for Roblox",
        }
        config = {
            "github": {"enabled": True, "queries_by_batch": {"Roblox": ["topic:roblox"]}},
            "filters": {"min_evidence_tier": 3},
            "output": {},
        }
        with tempfile.TemporaryDirectory() as tmp:
            config["output"] = {
                "sqlite_path": str(Path(tmp) / "research.sqlite3"),
                "csv_path": str(Path(tmp) / "research.csv"),
                "weekly_digest_path": str(Path(tmp) / "digest.md"),
            }
            with patch.object(topic, "collect", return_value=[good, bad]):
                discovered, inserted = topic.run(config)
            self.assertEqual((discovered, inserted), (2, 1))
            csv_text = (Path(tmp) / "research.csv").read_text(encoding="utf-8")
            self.assertIn("example/godot-coop", csv_text)
            self.assertNotIn("example/roblox-executor", csv_text)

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
        self.assertEqual(classify_topic("Blobfish-Games/godotsteam", 'GitHub query: "GodotSteam"'), "steam")

    def test_dry_run_does_not_write_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = {
                "github": {"enabled": True, "queries_by_batch": {"Steam and co-op": ["topic:multiplayer"]}},
                "output": {"sqlite_path": str(Path(tmp) / "db.sqlite")},
            }
            with patch.object(topic, "collect", return_value=[{"title": "test"}]):
                self.assertEqual(topic.run(config, dry_run=True), (1, 0))
            self.assertFalse((Path(tmp) / "db.sqlite").exists())

    def test_collector_reports_success_and_failure_counts_for_github_queries(self):
        config = {
            "github": {
                "enabled": True,
                "queries_by_batch": {"Roblox": ["topic:roblox", "topic:luau"]},
                "request_delay_seconds": 0,
            }
        }
        stats = {}
        with patch("aiopt.collector.request", side_effect=[b'{"items":[]}', RuntimeError("API unavailable")]):
            self.assertEqual(collect(config, stats=stats), [])
        self.assertEqual(stats, {
            "github_queries_attempted": 2,
            "github_queries_succeeded": 1,
            "github_queries_failed": 1,
        })

    def test_all_topic_queries_failing_does_not_create_empty_success_snapshot(self):
        config = {
            "github": {"enabled": True, "queries_by_batch": {"Roblox": ["topic:roblox"]}},
            "output": {},
        }
        with tempfile.TemporaryDirectory() as tmp:
            config["output"] = {
                "sqlite_path": str(Path(tmp) / "research.sqlite3"),
                "csv_path": str(Path(tmp) / "research.csv"),
                "weekly_digest_path": str(Path(tmp) / "digest.md"),
            }
            def failed_collect(config, token=None, stats=None):
                stats.update({
                    "github_queries_attempted": 3,
                    "github_queries_succeeded": 0,
                    "github_queries_failed": 3,
                })
                return []
            with patch.object(topic, "collect", side_effect=failed_collect):
                with self.assertRaisesRegex(RuntimeError, "All 3 GitHub repository-search queries failed"):
                    topic.run(config)
            self.assertFalse((Path(tmp) / "research.sqlite3").exists())
            self.assertFalse((Path(tmp) / "research.csv").exists())

    def test_successful_zero_result_query_is_not_treated_as_api_outage(self):
        config = {
            "github": {"enabled": True, "queries_by_batch": {"Roblox": ["topic:roblox"]}},
            "filters": {"min_evidence_tier": 3},
            "output": {},
        }
        with tempfile.TemporaryDirectory() as tmp:
            config["output"] = {
                "sqlite_path": str(Path(tmp) / "research.sqlite3"),
                "csv_path": str(Path(tmp) / "research.csv"),
                "weekly_digest_path": str(Path(tmp) / "digest.md"),
            }
            def empty_success(config, token=None, stats=None):
                stats.update({
                    "github_queries_attempted": 1,
                    "github_queries_succeeded": 1,
                    "github_queries_failed": 0,
                })
                return []
            with patch.object(topic, "collect", side_effect=empty_success):
                self.assertEqual(topic.run(config), (0, 0))
            self.assertTrue((Path(tmp) / "research.csv").exists())

    def test_empty_query_configuration_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "requires enabled GitHub queries"):
            topic.run({"github": {"enabled": True, "queries_by_batch": {}}})


if __name__ == "__main__":
    unittest.main()
