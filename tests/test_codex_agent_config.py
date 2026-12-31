"""Validate project-scoped Codex agent configuration and safety invariants."""
import unittest
from pathlib import Path

try:
    import tomllib
except ImportError:  # Python 3.10 compatibility; CI currently validates on 3.12.
    tomllib = None

ROOT = Path(__file__).resolve().parents[1]


class CodexAgentConfigTests(unittest.TestCase):
    @unittest.skipIf(tomllib is None, "tomllib is available in Python 3.11+")
    def test_project_defaults_enable_agents_with_bounded_concurrency(self):
        config = tomllib.loads((ROOT / ".codex/config.toml").read_text(encoding="utf-8"))
        agents = config["agents"]
        self.assertTrue(agents["enabled"])
        self.assertEqual(agents["max_concurrent_threads_per_session"], 3)
        self.assertTrue(agents["interrupt_message"])
        self.assertNotIn("default_subagent_model", agents)

    @unittest.skipIf(tomllib is None, "tomllib is available in Python 3.11+")
    def test_custom_agent_files_have_required_fields(self):
        expected = {"explorer", "research_scout", "reviewer", "docs_researcher", "worker"}
        files = sorted((ROOT / ".codex/agents").glob("*.toml"))
        self.assertEqual({tomllib.loads(p.read_text(encoding="utf-8"))["name"] for p in files}, expected)
        for path in files:
            agent = tomllib.loads(path.read_text(encoding="utf-8"))
            self.assertTrue(agent["description"].strip())
            self.assertTrue(agent["developer_instructions"].strip())

    @unittest.skipIf(tomllib is None, "tomllib is available in Python 3.11+")
    def test_read_only_roles_disable_optional_write_surfaces(self):
        for name in ("explorer", "research-scout", "reviewer", "docs-researcher"):
            with self.subTest(agent=name):
                agent = tomllib.loads((ROOT / ".codex/agents" / f"{name}.toml").read_text(encoding="utf-8"))
                features = agent["features"]
                for key in ("shell_tool", "apps", "plugins", "memories", "request_permissions_tool"):
                    self.assertFalse(features[key], f"{name} unexpectedly enables {key}")
                self.assertIn("inherit", agent["developer_instructions"].lower())


if __name__ == "__main__":
    unittest.main()
