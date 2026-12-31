"""Regression tests for isolated research scout execution."""
import json
import tempfile
import unittest
from pathlib import Path

from aiopt.automation.research import ResearchCandidate
from aiopt.automation.scout import run_research_scout


class ResearchScoutTests(unittest.TestCase):
    def candidate(self, **changes):
        values = dict(candidate_id="r-1", collected_date="2026-12-31", topic="ai_research",
                      title="Research systems", source_name="Example Lab",
                      source_url="https://example.org/paper", summary="Snippet",
                      discovery_tier=2, discovery_score=3, evidence_signals="rss")
        values.update(changes)
        return ResearchCandidate(**values)

    def test_runs_child_and_persists_handoff_and_usage(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_research_scout([self.candidate()], Path(tmp) / "out")
            artifact = json.loads(Path(result["artifact"]).read_text(encoding="utf-8"))
            self.assertEqual(result["result_count"], 1)
            self.assertEqual(artifact["agent_role"], "research_scout")
            self.assertEqual(artifact["execution_mode"], "isolated_subprocess")
            self.assertFalse(artifact["is_os_sandbox"])
            self.assertEqual(artifact["results"][0]["metadata_status"], "metadata_complete")
            self.assertEqual(artifact["results"][0]["review_status"], "candidate_unverified")
            self.assertEqual(artifact["usage"]["process_invocations"], 1)
            self.assertIsNone(artifact["usage"]["provider_input_tokens"])

    def test_incomplete_metadata_is_reported_not_promoted(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_research_scout([self.candidate(source_name="")], tmp)
            artifact = json.loads(Path(result["artifact"]).read_text(encoding="utf-8"))
            self.assertEqual(artifact["results"][0]["metadata_status"], "metadata_incomplete")
            self.assertEqual(artifact["review_status"], "candidate_unverified")

    def test_rejects_oversized_batch_before_spawn(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "candidate count"):
                run_research_scout([self.candidate()] * 501, tmp)

    def test_rejects_invalid_timeout(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "timeout_seconds"):
                run_research_scout([], tmp, timeout_seconds=0)


if __name__ == "__main__":
    unittest.main()
