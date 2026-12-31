"""Regression tests for isolated research scout execution and resource bounds."""
import json
import tempfile
import unittest
from pathlib import Path

from aiopt.automation.research import ResearchCandidate
from aiopt.automation.scout import (
    MAX_BATCH_BYTES, _child_environment, run_research_scout,
)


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

    def test_unicode_round_trips_over_utf8_protocol(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_research_scout([self.candidate(title="研究システム")], tmp)
            artifact = json.loads(Path(result["artifact"]).read_text(encoding="utf-8"))
            self.assertEqual(artifact["results"][0]["metadata_status"], "metadata_complete")

    def test_invalid_or_out_of_range_url_port_is_incomplete(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_research_scout([self.candidate(source_url="https://example.org:99999/paper")], tmp)
            artifact = json.loads(Path(result["artifact"]).read_text(encoding="utf-8"))
            self.assertFalse(artifact["results"][0]["checks"]["https_url"])
            self.assertEqual(artifact["results"][0]["metadata_status"], "metadata_incomplete")

    def test_collection_date_is_not_mislabeled_as_publication_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_research_scout([self.candidate()], tmp)
            artifact = json.loads(Path(result["artifact"]).read_text(encoding="utf-8"))
            checks = artifact["results"][0]["checks"]
            self.assertIn("collection_date_present", checks)
            self.assertNotIn("publication_date_present", checks)

    def test_rejects_infinite_or_oversized_iterable_without_consuming_all(self):
        consumed = []
        def endless():
            n = 0
            while True:
                consumed.append(n)
                yield self.candidate(candidate_id=str(n))
                n += 1
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "candidate count"):
                run_research_scout(endless(), tmp)
        self.assertEqual(len(consumed), 501)

    def test_rejects_oversized_serialized_input_before_full_batch_build(self):
        oversized = self.candidate(summary="x" * (MAX_BATCH_BYTES + 1))
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "size limit"):
                run_research_scout([oversized], tmp)

    def test_rejects_huge_string_before_json_encoder_allocates_escape_copy(self):
        oversized = self.candidate(summary="x" * (MAX_BATCH_BYTES // 6 + 1))
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "size limit"):
                run_research_scout([oversized], tmp)

    def test_windows_environment_retains_required_runtime_variables_only(self):
        env = _child_environment({
            "PATH": "C:\\Python", "SYSTEMROOT": "C:\\Windows",
            "WINDIR": "C:\\Windows", "OPENAI_API_KEY": "do-not-forward",
            "HOME": "do-not-forward",
        }, platform="nt")
        self.assertEqual(env["SYSTEMROOT"], "C:\\Windows")
        self.assertNotIn("OPENAI_API_KEY", env)
        self.assertNotIn("HOME", env)

    def test_rejects_invalid_timeout(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "timeout_seconds"):
                run_research_scout([], tmp, timeout_seconds=0)


if __name__ == "__main__":
    unittest.main()
