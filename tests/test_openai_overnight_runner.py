import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.openai_overnight_runner import _successful_test_check, _usage_counts, apply_patch, check, path, read_file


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

    def test_read(self):
        self.assertEqual(read_file(self.r, "a.txt"), "old\n")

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

    def test_unknown_check(self):
        with self.assertRaises(ValueError):
            check(self.r, "shell")


if __name__ == "__main__":
    unittest.main()
