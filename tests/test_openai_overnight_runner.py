import subprocess,tempfile,unittest
from pathlib import Path
from tools.openai_overnight_runner import apply_patch,check,path,read_file
class SafetyTests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory(); self.r=Path(self.t.name); subprocess.run(["git","init","-q"],cwd=self.r,check=True)
  (self.r/"a.txt").write_text("old\n"); subprocess.run(["git","add","."],cwd=self.r,check=True)
  subprocess.run(["git","-c","user.name=T","-c","user.email=t@x","commit","-qm","init"],cwd=self.r,check=True)
 def tearDown(self): self.t.cleanup()
 def test_read(self): self.assertEqual(read_file(self.r,"a.txt"),"old\n")
 def test_traversal(self):
  with self.assertRaises(ValueError): path(self.r,"../bad")
 def test_absolute(self):
  with self.assertRaises(ValueError): path(self.r,str(self.r/"a.txt"))
 def test_apply(self):
  d="--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-old\n+new\n"; apply_patch(self.r,d); self.assertEqual((self.r/"a.txt").read_text(),"new\n")
 def test_delete_rejected(self):
  with self.assertRaises(ValueError): apply_patch(self.r,"--- a/a.txt\n+++ /dev/null\n@@ -1 +0,0 @@\n-old\n")
 def test_protected(self):
  with self.assertRaises(ValueError): apply_patch(self.r,"--- a/.github/workflows/x.yml\n+++ b/.github/workflows/x.yml\n@@ -1 +1 @@\n-a\n+b\n")
 def test_unknown_check(self):
  with self.assertRaises(ValueError): check(self.r,"shell")
if __name__=="__main__": unittest.main()
