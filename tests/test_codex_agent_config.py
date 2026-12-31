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
        expected = {"explorer", "research_scout", "reviewer", "docs_researcher", "blood_researcher", "worker"}
        files = sorted((ROOT / ".codex/agents").glob("*.toml"))
        self.assertEqual({tomllib.loads(p.read_text(encoding="utf-8"))["name"] for p in files}, expected)
        for path in files:
            agent = tomllib.loads(path.read_text(encoding="utf-8"))
            self.assertTrue(agent["description"].strip())
            self.assertTrue(agent["developer_instructions"].strip())

    @unittest.skipIf(tomllib is None, "tomllib is available in Python 3.11+")
    def test_read_only_roles_explicitly_defer_security_to_parent_sandbox(self):
        for name in ("explorer", "research-scout", "reviewer", "docs-researcher", "blood-researcher"):
            with self.subTest(agent=name):
                agent = tomllib.loads((ROOT / ".codex/agents" / f"{name}.toml").read_text(encoding="utf-8"))
                instructions = agent["developer_instructions"].lower()
                self.assertIn("do not edit", instructions)
                self.assertIn("inherit", instructions)
                self.assertNotIn("features", agent)  # Preserve tools needed for read-only inspection.\n        blood = tomllib.loads((ROOT / ".codex/agents/blood-researcher.toml").read_text(encoding="utf-8"))\n        blood_instructions = blood["developer_instructions"].lower()\n        self.assertIn("do not edit any files in the current project repository", blood_instructions)\n        self.assertIn("do not create branches, commits", blood_instructions)\n        self.assertIn("do not use write-capable tools", blood_instructions)

    @unittest.skipIf(tomllib is None, "tomllib is available in Python 3.11+")
    def test_worker_is_scoped_and_does_not_claim_its_own_sandbox(self):
        worker = tomllib.loads((ROOT / ".codex/agents/worker.toml").read_text(encoding="utf-8"))
        instructions = worker["developer_instructions"].lower()
        self.assertIn("allowed paths", instructions)
        self.assertIn("do not broaden scope", instructions)
        self.assertNotIn("sandbox_mode", worker)


if __name__ == "__main__":
    unittest.main()
