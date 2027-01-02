import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from tools.openai_overnight_runner import MAX_MODEL_TURNS, MAX_READ_CHARS, _sandboxed_test_run, _successful_test_check, _usage_counts, apply_patch, check, path, read_file, run


class SafetyTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.r = Path(self.t.name)
        subprocess.run(["git", "init", "-q"], cwd=self.r, check=True)
        (self.r / "a.txt").write_text("old\n")
        (self.r / ".env").write_text("SECRET=do-not-read\n")
        subprocess.run(["git", "add", "."], cwd=self.r, check=True)
        subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@x", "commit", "-qm", "init"], cwd=self.r, check=True)

    def tearDown(self):
        self.t.cleanup()

    def test_hosted_workflow_default_is_a_read_only_smoke(self):
        workflow = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "openai-runner.yml"
        content = workflow.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", content)
        self.assertIn("Read README.md, report its title and first heading, and run the fixed tests check. Do not modify files.", content)
        self.assertNotIn("workflow_run:", content)

    def test_read(self):
        self.assertEqual(read_file(self.r, "a.txt"), "old\n")

    def test_read_output_is_bounded(self):
        (self.r / "large.txt").write_text("x" * (MAX_READ_CHARS + 500), encoding="utf-8")
        self.assertEqual(len(read_file(self.r, "large.txt")), MAX_READ_CHARS)

    def test_sensitive_file_read_rejected(self):
        with self.assertRaisesRegex(ValueError, "sensitive"):
            read_file(self.r, ".env")

    def test_sensitive_nested_file_read_rejected(self):
        with self.assertRaisesRegex(ValueError, "sensitive"):
            read_file(self.r, "config/credentials.json")

    def test_traversal(self):
        with self.assertRaises(ValueError):
            path(self.r, "../bad")

    def test_absolute(self):
        with self.assertRaises(ValueError):
            path(self.r, str(self.r / "a.txt"))

    def test_apply(self):
        diff = "--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-old\n+new\n"
        apply_patch(self.r, diff)
        self.assertEqual((self.r / "a.txt").read_text(), "new\n")

    def test_write_scope_enforced(self):
        diff = "--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-old\n+new\n"
        with self.assertRaisesRegex(ValueError, "write scope"):
            apply_patch(self.r, diff, ("src/", "tests/"))

    def test_delete_rejected(self):
        with self.assertRaises(ValueError):
            apply_patch(self.r, "--- a/a.txt\n+++ /dev/null\n@@ -1 +0,0 @@\n-old\n")

    def test_protected(self):
        with self.assertRaises(ValueError):
            apply_patch(self.r, "--- a/.github/workflows/x.yml\n+++ b/.github/workflows/x.yml\n@@ -1 +1 @@\n-a\n+b\n")

    def test_secret_patch_rejected(self):
        with self.assertRaisesRegex(ValueError, "protected"):
            apply_patch(self.r, "--- a/.env\n+++ b/.env\n@@ -1 +1 @@\n-SECRET=old\n+SECRET=new\n")

    def test_usage_counts_preserve_cached_tokens_and_fallback_total(self):
        class Details:
            cached_tokens = 12
        class Usage:
            input_tokens = 80
            output_tokens = 20
            total_tokens = 100
            input_tokens_details = Details()
        self.assertEqual(_usage_counts(Usage()), (80, 20, 12))

        class LegacyUsage:
            total_tokens = 55
        self.assertEqual(_usage_counts(LegacyUsage()), (55, 0, 0))
        self.assertEqual(_usage_counts(None), (0, 0, 0))

    def test_successful_test_check_requires_tests_and_true_pass(self):
        self.assertTrue(_successful_test_check('{"check":"tests","passed":true}'))
        self.assertFalse(_successful_test_check('{"check":"compile","passed":true}'))
        self.assertFalse(_successful_test_check('{"check":"tests","passed":false}'))
        self.assertFalse(_successful_test_check("not-json"))

    def test_tests_fail_closed_without_bubblewrap(self):
        with patch("tools.openai_overnight_runner.shutil.which", return_value=None):
            with self.assertRaisesRegex(RuntimeError, "bubblewrap is required"):
                check(self.r, "tests")

    def test_tests_run_in_network_isolated_credential_free_sandbox(self):
        completed = SimpleNamespace(returncode=0, stdout="sandbox ok", stderr="")
        with patch("tools.openai_overnight_runner.shutil.which", return_value="/usr/bin/bwrap"), \
             patch("tools.openai_overnight_runner.subprocess.run", return_value=completed) as run_process:
            result = json.loads(check(self.r, "tests"))
        command = run_process.call_args.args[0]
        environment = run_process.call_args.kwargs["env"]
        self.assertTrue(result["passed"])
        self.assertIn("--unshare-net", command)
        self.assertIn("--unshare-pid", command)
        self.assertIn("unittest", command)
        self.assertNotIn("OPENAI_API_KEY", environment)
        self.assertNotIn("GITHUB_TOKEN", environment)

    def test_sandbox_copy_excludes_all_sensitive_paths(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "README.md").write_text("safe fixture", encoding="utf-8")
        (root / "config").mkdir()
        (root / "config" / "credentials.json").write_text("must-not-copy", encoding="utf-8")
        (root / "certs").mkdir()
        (root / "certs" / "private.pem").write_text("must-not-copy", encoding="utf-8")
        (root / ".pypirc").write_text("must-not-copy", encoding="utf-8")
        (root / ".env.custom").write_text("must-not-copy", encoding="utf-8")
        (root / "safe.txt").write_text("safe", encoding="utf-8")
        workflow_dir = root / ".github" / "workflows"
        workflow_dir.mkdir(parents=True)
        (workflow_dir / "context-compaction.yml").write_text("name: context fixture", encoding="utf-8")
        (workflow_dir / "openai-runner.yml").write_text("name: must-not-copy", encoding="utf-8")
        completed = SimpleNamespace(returncode=0, stdout="sandbox ok", stderr="")
        def inspect_copy(command, **kwargs):
            workspace = Path(command[command.index("--bind") + 1])
            self.assertTrue((workspace / "safe.txt").is_file())
            self.assertFalse((workspace / "config" / "credentials.json").exists())
            self.assertFalse((workspace / "certs" / "private.pem").exists())
            self.assertFalse((workspace / ".pypirc").exists())
            self.assertFalse((workspace / ".env.custom").exists())
            self.assertFalse((workspace / ".git").exists())
            self.assertTrue((workspace / ".github" / "workflows" / "context-compaction.yml").is_file())
            self.assertFalse((workspace / ".github" / "workflows" / "openai-runner.yml").exists())
            return completed
        with patch("tools.openai_overnight_runner.shutil.which", return_value="/usr/bin/bwrap"), \
             patch("tools.openai_overnight_runner.subprocess.run", side_effect=inspect_copy):
            result = _sandboxed_test_run(root)
        self.assertEqual(result.returncode, 0)

    def test_sandbox_rejects_symlinked_workflow_fixture(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        workflow_dir = root / ".github" / "workflows"
        workflow_dir.mkdir(parents=True)
        secret = root / "private.pem"
        secret.write_text("must-not-copy", encoding="utf-8")
        (workflow_dir / "context-compaction.yml").symlink_to(secret)
        with patch("tools.openai_overnight_runner.shutil.which", return_value="/usr/bin/bwrap"):
            with self.assertRaisesRegex(ValueError, "must not be a symlink"):
                _sandboxed_test_run(root)

    def test_unknown_check(self):
        with self.assertRaises(ValueError):
            check(self.r, "shell")


class RunnerIntegrationTests(unittest.TestCase):
    def _repo(self):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        (root / "README.md").write_text("fixture\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@x", "commit", "-qm", "init"], cwd=root, check=True)
        return temp, root

    def _response(self, call=None, text=""):
        usage = SimpleNamespace(
            input_tokens=10,
            output_tokens=5,
            total_tokens=15,
            input_tokens_details=SimpleNamespace(cached_tokens=2),
        )
        return SimpleNamespace(
            id="response-id",
            usage=usage,
            output=[call] if call else [],
            output_text=text,
        )

    def _call(self, name, args, call_id):
        return SimpleNamespace(
            type="function_call",
            name=name,
            arguments=json.dumps(args),
            call_id=call_id,
        )

    def _client_module(self, responses):
        class FakeResponses:
            def __init__(self):
                self.index = 0

            def create(inner_self, **kwargs):
                response = responses[inner_self.index]
                inner_self.index += 1
                return response

        return SimpleNamespace(OpenAI=lambda **kwargs: SimpleNamespace(responses=FakeResponses()))

    def test_bounded_run_requires_and_reaches_human_review(self):
        temp, root = self._repo()
        self.addCleanup(temp.cleanup)
        responses = [
            self._response(self._call("read_file", {"path": "README.md"}, "c1")),
            self._response(self._call("apply_patch", {"unified_diff": "fixture"}, "c2")),
            self._response(self._call("run_check", {"check_id": "tests"}, "c3")),
            self._response(text="Patch is ready for human review."),
        ]
        def fake_tool(root, name, args, spec):
            if name == "apply_patch":
                return "Patch applied; run checks and inspect git_diff."
            if name == "run_check":
                return '{"check":"tests","passed":true}'
            return "read output"
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"}), \
             patch.dict("sys.modules", {"openai": self._client_module(responses)}), \
             patch("tools.openai_overnight_runner.tool", side_effect=fake_tool):
            result = run(root, "Make a bounded documentation fix.", "gpt-6-luna")
        self.assertIn("Task status: awaiting_review", result)
        self.assertIn('"tool_calls": 3', result)

    def test_last_tool_response_does_not_issue_an_extra_api_request(self):
        temp, root = self._repo()
        self.addCleanup(temp.cleanup)
        responses = [
            self._response(self._call("read_file", {"path": "README.md"}, f"c{i}"))
            for i in range(1, MAX_MODEL_TURNS + 1)
        ]
        class FakeResponses:
            def __init__(self):
                self.index = 0
            def create(self, **kwargs):
                if self.index >= len(responses):
                    raise AssertionError("unexpected seventh Responses API request")
                item = responses[self.index]
                self.index += 1
                return item
        fake_responses = FakeResponses()
        fake_openai = SimpleNamespace(OpenAI=lambda **kwargs: SimpleNamespace(responses=fake_responses))
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"}), \
             patch.dict("sys.modules", {"openai": fake_openai}):
            with self.assertRaisesRegex(RuntimeError, "no additional API request was issued"):
                run(root, "Inspect one small repository issue.", "gpt-6-luna")
        self.assertEqual(fake_responses.index, MAX_MODEL_TURNS)

    def test_any_patch_after_tests_invalidates_test_success(self):
        temp, root = self._repo()
        self.addCleanup(temp.cleanup)
        first = self._response()
        first.output = [
            self._call("read_file", {"path": "README.md"}, "c1"),
            self._call("apply_patch", {"unified_diff": "fixture-1"}, "c2"),
            self._call("run_check", {"check_id": "tests"}, "c3"),
        ]
        responses = [
            first,
            self._response(self._call("apply_patch", {"unified_diff": "fixture-2"}, "c4")),
            self._response(text="Attempt to finish without rerunning tests."),
        ]
        def fake_tool(root, name, args, spec):
            if name == "apply_patch":
                return "Patch applied; run checks and inspect git_diff."
            if name == "run_check":
                return '{"check":"tests","passed":true}'
            return "read output"
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"}), \
             patch.dict("sys.modules", {"openai": self._client_module(responses)}), \
             patch("tools.openai_overnight_runner.tool", side_effect=fake_tool):
            with self.assertRaisesRegex(RuntimeError, "no successful full test-suite run"):
                run(root, "Make a bounded documentation fix.", "gpt-6-luna")


if __name__ == "__main__":
    unittest.main()
