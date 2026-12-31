#!/usr/bin/env python3
"""Restricted OpenAI Responses API repository runner."""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
MAX_FILE=200_000
MAX_DIFF=100_000
TOOLS=[
 {"type":"function","name":"read_file","description":"Read a UTF-8 file within the repository.","parameters":{"type":"object","properties":{"path":{"type":"string"}},"required":["path"],"additionalProperties":False}},
 {"type":"function","name":"apply_patch","description":"Apply a validated text-only unified diff.","parameters":{"type":"object","properties":{"unified_diff":{"type":"string"}},"required":["unified_diff"],"additionalProperties":False}},
 {"type":"function","name":"run_check","description":"Run fixed check: compile, tests, or json-config.","parameters":{"type":"object","properties":{"check_id":{"type":"string","enum":["compile","tests","json-config"]}},"required":["check_id"],"additionalProperties":False}},
 {"type":"function","name":"git_diff","description":"Return the current text diff.","parameters":{"type":"object","properties":{},"required":[],"additionalProperties":False}},
]
INSTRUCTIONS="""Work only on the supplied repository task. Inspect before editing and make the smallest change. Use only supplied tools. Never access credentials/environment, network, install packages, deploy, publish, delete files, modify CI workflows or dependency policy, or run arbitrary commands. Run relevant checks. Never claim a check passed unless you ran it."""
def path(root,rel):
 p=Path(rel)
 if not isinstance(rel,str) or not rel or p.is_absolute() or ".." in p.parts or ".git" in p.parts: raise ValueError("unsafe path")
 base=root.resolve(); out=(base/p).resolve(strict=False)
 if out!=base and base not in out.parents: raise ValueError("path escapes repository")
 cur=base
 for part in p.parts:
  cur=cur/part
  if cur.is_symlink(): raise ValueError("symlinks rejected")
 return out
def read_file(root,rel):
 p=path(root,rel)
 if not p.is_file() or p.stat().st_size>MAX_FILE: raise ValueError("missing file or file too large")
 return p.read_text(encoding="utf-8")[-12000:]
def apply_patch(root,diff):
 if not isinstance(diff,str) or not diff.strip() or len(diff.encode())>MAX_DIFF: raise ValueError("empty or oversized patch")
 if "GIT binary patch" in diff or re.search(r"^(?:deleted file mode|new file mode|old mode|new mode|rename from|rename to) ",diff,re.M): raise ValueError("binary, mode, and rename patches rejected")
 paths=re.findall(r"^(?:\+\+\+|---) ([ab]/[^\t\n]+|/dev/null)(?:\t.*)?$",diff,re.M)
 if not paths or re.search(r"^\+\+\+ /dev/null",diff,re.M): raise ValueError("invalid patch paths or deletion")
 for x in paths:
  if x=="/dev/null": continue
  rel=x[2:]
  if rel.startswith((".github/workflows/","pyproject.toml",".gitignore")) or Path(rel).name.lower() in {".env","credentials","id_rsa"} or rel.lower().endswith((".pem",".key",".p12")): raise ValueError("protected file")
  path(root,rel)
 for args in (["git","apply","--check","-"],["git","apply","-"]):
  p=subprocess.run(args,cwd=root,input=diff,text=True,capture_output=True,timeout=15)
  if p.returncode: raise ValueError(p.stderr[-1500:])
 return "Patch applied; run checks and inspect git_diff."
def check(root,name):
 cmds={"compile":[sys.executable,"-m","compileall","-q","src","run_collector.py","tools/openai_overnight_runner.py"],"tests":[sys.executable,"-m","unittest","discover","-s","tests","-v"],"json-config":[sys.executable,"-m","json.tool","config.json"]}
 if name not in cmds: raise ValueError("unknown check")
 env={"PATH":os.environ.get("PATH",""),"PYTHONPATH":os.pathsep.join([".","src"]),"PYTHONDONTWRITEBYTECODE":"1"}
 p=subprocess.run(cmds[name],cwd=root,env=env,text=True,capture_output=True,timeout=180)
 return json.dumps({"check":name,"exit_code":p.returncode,"passed":p.returncode==0,"output":(p.stdout+p.stderr)[-12000:]})
def tool(root,name,args):
 if name=="read_file": return read_file(root,args["path"])
 if name=="apply_patch": return apply_patch(root,args["unified_diff"])
 if name=="run_check": return check(root,args["check_id"])
 if name=="git_diff":
  p=subprocess.run(["git","diff","--no-ext-diff"],cwd=root,text=True,capture_output=True,timeout=15)
  return p.stdout[-12000:]
 raise ValueError("tool not allowlisted")
def run(root,task,model):
 if not os.environ.get("OPENAI_API_KEY"): raise RuntimeError("OPENAI_API_KEY missing")
 if not task.strip() or len(task)>8000: raise ValueError("task length invalid")
 p=subprocess.run(["git","status","--porcelain"],cwd=root,text=True,capture_output=True,timeout=10)
 if p.returncode or p.stdout.strip(): raise RuntimeError("working tree must be clean")
 from openai import OpenAI
 client=OpenAI(timeout=60,max_retries=1)
 r=client.responses.create(model=model,instructions=INSTRUCTIONS,input=f"Repository: {root}\nTask: {task}",tools=TOOLS,max_output_tokens=1500)
 tokens=calls=0
 for _ in range(6):
  usage=getattr(r,"usage",None)
  if usage: tokens+=int(getattr(usage,"total_tokens",0) or 0)
  if tokens>30000: raise RuntimeError("total token ceiling reached")
  fc=[x for x in r.output if getattr(x,"type",None)=="function_call"]
  if not fc: return getattr(r,"output_text","") or "No final text."
  outputs=[]
  for x in fc:
   calls+=1
   if calls>12: raise RuntimeError("tool-call ceiling reached")
   try: result=tool(root,x.name,json.loads(x.arguments))
   except Exception as e: result=json.dumps({"error":str(e)})
   outputs.append({"type":"function_call_output","call_id":x.call_id,"output":result[:12000]})
  r=client.responses.create(model=model,instructions=INSTRUCTIONS,previous_response_id=r.id,input=outputs,tools=TOOLS,max_output_tokens=1500)
 raise RuntimeError("model-turn ceiling reached")
def main():
 a=argparse.ArgumentParser(); a.add_argument("--task",required=True); a.add_argument("--model",default=os.getenv("OPENAI_MODEL","gpt-6-luna")); x=a.parse_args()
 root=Path(__file__).resolve().parents[1]
 try:
  print(run(root,x.task,x.model))
  print("\n--- DIFF ---\n"+tool(root,"git_diff",{}))
  return 0
 except Exception as e: print("Runner stopped safely: "+str(e),file=sys.stderr); return 1
if __name__=="__main__": raise SystemExit(main())
