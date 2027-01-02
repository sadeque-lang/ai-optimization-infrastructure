#!/usr/bin/env python3
"""Restricted OpenAI Responses API repository runner."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

MAX_FILE = 200_000
MAX_DIFF = 100_000
MAX_READ_CHARS = 5_000
MAX_TASK_CHARS = 3_000
MAX_OUTPUT_TOKENS = 900
MAX_MODEL_TURNS = 4
MAX_TOOL_CALLS = 8
TOOLS = [
    {"type": "function", "name": "read_file", "description": "Read a non-sensitive UTF-8 file within the repository.", "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"], "additionalProperties": False}},
    {"type": "function", "name": "apply_patch", "description": "Apply a validated text-only unified diff within the task write scope.", "parameters": {"type": "object", "properties": {"unified_diff": {"type": "string"}}, "required": ["unified_diff"], "additionalProperties": False}},
    {"type": "function", "name": "run_check", "description": "Run fixed check: compile, tests, or json-config.", "parameters": {"type": "object", "properties": {"check_id": {"type": "string", "enum": ["compile", "tests", "json-config"]}}, "required": ["check_id"], "additionalProperties": False}},
    {"type": "function", "name": "git_diff", "description": "Return the current text diff.", "parameters": {"type": "object", "properties": {}, "required": [], "additionalProperties": False}},
]
INSTRUCTIONS = """Work only on the supplied repository task. Inspect before editing and make the smallest change. Use only supplied tools and respect the task write scope. Never access credentials or environment variables, network, install packages, deploy, publish, delete files, modify CI workflows or dependency policy, or run arbitrary commands. Run the full tests after the final patch. Never claim a check passed unless you ran it. Read only the smallest relevant files, one at a time; do not request repository-wide dumps. Keep tool outputs concise and stop when the acceptance criteria are met."""

SENSITIVE_NAMES = {".env", ".env.local", ".env.production", ".envrc", ".netrc", ".npmrc", ".pypirc", ".ssh", ".aws", ".kube", "credentials", "credentials.json", "id_rsa", "id_ed25519", "secrets.json", "service-account.json", "application_default_credentials.json", "token.json"}
SENSITIVE_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".token")


def path(root, rel):
    if not isinstance(rel, str) or not rel:
        raise ValueError("unsafe path")
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts or ".git" in p.parts:
        raise ValueError("unsafe path")
    base = root.resolve()
    out = (base / p).resolve(strict=False)
    if out != base and base not in out.parents:
        raise ValueError("path escapes repository")
    cur = base
    for part in p.parts:
        cur = cur / part
        if cur.is_symlink():
            raise ValueError("symlinks rejected")
    return out


def _sensitive(rel):
    p = Path(rel)
    lowered = [part.lower() for part in p.parts]
    name = p.name.lower()
    return any(part in SENSITIVE_NAMES or part.startswith(".env.") for part in lowered) or name.endswith(SENSITIVE_SUFFIXES)


def _in_write_scope(rel, scopes):
    candidate = Path(rel).as_posix()
    for scope in scopes:
        normalized = Path(scope).as_posix().strip("/")
        if normalized and (candidate == normalized or candidate.startswith(normalized + "/")):
            return True
    return False


def _usage_counts(usage):
    """Extract provider-reported usage without guessing unavailable telemetry."""
    if usage is None:
        return 0, 0, 0
    input_tokens = int(getattr(usage, "input_tokens", 0) or 0)
    output_tokens = int(getattr(usage, "output_tokens", 0) or 0)
    details = getattr(usage, "input_tokens_details", None)
    cached_tokens = int(getattr(details, "cached_tokens", 0) or 0) if details else 0
    total_tokens = int(getattr(usage, "total_tokens", 0) or 0)
    if input_tokens == 0 and output_tokens == 0 and total_tokens:
        input_tokens = total_tokens
    return input_tokens, output_tokens, cached_tokens


def _successful_test_check(result):
    try:
        value = json.loads(result)
    except (TypeError, ValueError):
        return False
    return value.get("check") == "tests" and value.get("passed") is True


def read_file(root, rel):
    if _sensitive(rel):
        raise ValueError("sensitive files are not readable")
    p = path(root, rel)
    if not p.is_file() or p.stat().st_size > MAX_FILE:
        raise ValueError("missing file or file too large")
    return p.read_text(encoding="utf-8")[:MAX_READ_CHARS]


def apply_patch(root, diff, write_scope=None):
    if not isinstance(diff, str) or not diff.strip() or len(diff.encode()) > MAX_DIFF:
        raise ValueError("empty or oversized patch")
    if "GIT binary patch" in diff or re.search(r"^(?:deleted file mode|new file mode|old mode|new mode|rename from|rename to) ", diff, re.M):
        raise ValueError("binary, mode, and rename patches rejected")
    paths = re.findall(r"^(?:\+\+\+|---) ([ab]/[^\t\n]+|/dev/null)(?:\t.*)?$", diff, re.M)
    if not paths or re.search(r"^\+\+\+ /dev/null", diff, re.M):
        raise ValueError("invalid patch paths or deletion")
    for item in paths:
        if item == "/dev/null":
            continue
        rel = item[2:]
        if _sensitive(rel) or rel.startswith((".github/workflows/",)) or Path(rel).name.lower() in {"pyproject.toml", ".gitignore", "poetry.lock", "uv.lock", "requirements.txt"}:
            raise ValueError("protected file")
        if write_scope is not None and not _in_write_scope(rel, write_scope):
            raise ValueError("patch path is outside the task write scope")
        path(root, rel)
    for args in (["git", "apply", "--check", "-"], ["git", "apply", "-"]):
        result = subprocess.run(args, cwd=root, input=diff, text=True, capture_output=True, timeout=15)
        if result.returncode:
            raise ValueError(result.stderr[-1500:])
    return "Patch applied; run checks and inspect git_diff."


def _sandboxed_test_run(root):
    """Run repository tests from a credential-free copy in a network-isolated bubblewrap sandbox."""
    bwrap = shutil.which("bwrap")
    if not bwrap:
        raise RuntimeError("bubblewrap is required; refusing to execute untrusted repository tests")
    python_exe = Path(sys.executable).resolve()
    python_root = python_exe.parents[1]
    with tempfile.TemporaryDirectory(prefix="aiopt-openai-tests-") as temporary:
        sandbox_root = Path(temporary) / "workspace"
        root_path = Path(root).resolve()
        ignored_by_pattern = shutil.ignore_patterns(
            ".git", ".github", ".venv", "venv", "node_modules", "build", "dist",
            "__pycache__", "*.pyc", ".pytest_cache", ".mypy_cache", ".cache",
        )

        def ignore_test_copy(directory, names):
            ignored = set(ignored_by_pattern(directory, names))
            current = Path(directory)
            for name in names:
                candidate = current / name
                try:
                    relative = candidate.relative_to(root_path).as_posix()
                except ValueError:
                    ignored.add(name)
                    continue
                if _sensitive(relative):
                    ignored.add(name)
            return ignored

        shutil.copytree(root_path, sandbox_root, ignore=ignore_test_copy)
        # One inert workflow definition is an explicit test fixture for the
        # compaction guard; never copy the runner workflow or other CI files.
        workflow_source = root_path / ".github" / "workflows" / "context-compaction.yml"
        if workflow_source.exists() or workflow_source.is_symlink():
            # Do not follow links from the host repository into credential or
            # arbitrary files while constructing the model-visible sandbox.
            if workflow_source.is_symlink():
                raise ValueError("context-compaction workflow fixture must not be a symlink")
            resolved_source = workflow_source.resolve(strict=True)
            try:
                relative_source = resolved_source.relative_to(root_path).as_posix()
            except ValueError as exc:
                raise ValueError("context-compaction workflow fixture must stay inside the repository") from exc
            if _sensitive(relative_source) or not resolved_source.is_file():
                raise ValueError("context-compaction workflow fixture must be a regular non-sensitive file")
            workflow_target = sandbox_root / ".github" / "workflows" / "context-compaction.yml"
            workflow_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(resolved_source, workflow_target)
        command = [
            bwrap,
            "--unshare-net",
            "--unshare-pid",
            "--die-with-parent",
            "--new-session",
            "--ro-bind", "/usr", "/usr",
            "--ro-bind", "/bin", "/bin",
            "--ro-bind", "/lib", "/lib",
            "--ro-bind", "/lib64", "/lib64",
            "--ro-bind", "/etc", "/etc",
            "--ro-bind", str(python_root), str(python_root),
            "--proc", "/proc",
            "--dev", "/dev",
            "--tmpfs", "/tmp",
            "--dir", "/home",
            "--dir", "/home/runner",
            "--bind", str(sandbox_root), "/workspace",
            "--chdir", "/workspace",
            "--setenv", "HOME", "/home/runner",
            "--setenv", "TMPDIR", "/tmp",
            "--setenv", "PATH", str(python_root / "bin") + ":/usr/bin:/bin",
            "--setenv", "PYTHONPATH", os.pathsep.join(["/workspace", "/workspace/src"]),
            "--setenv", "PYTHONDONTWRITEBYTECODE", "1",
            str(python_exe), "-m", "unittest", "discover", "-s", "tests", "-v",
        ]
        sandbox_env = {
            "PATH": os.environ.get("PATH", ""),
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        return subprocess.run(
            command, cwd=root, env=sandbox_env, text=True,
            capture_output=True, timeout=180,
        )


def check(root, name):
    if name == "tests":
        result = _sandboxed_test_run(root)
    else:
        cmds = {
            "compile": [sys.executable, "-m", "compileall", "-q", "src", "run_collector.py", "tools/openai_overnight_runner.py"],
            "json-config": [sys.executable, "-m", "json.tool", "config.json"],
        }
        if name not in cmds:
            raise ValueError("unknown check")
        env = {"PATH": os.environ.get("PATH", ""), "PYTHONPATH": os.pathsep.join([".", "src"]), "PYTHONDONTWRITEBYTECODE": "1"}
        result = subprocess.run(cmds[name], cwd=root, env=env, text=True, capture_output=True, timeout=180)
    return json.dumps({"check": name, "exit_code": result.returncode, "passed": result.returncode == 0, "output": (result.stdout + result.stderr)[-12000:]})


def tool(root, name, args, task_spec):
    if name not in task_spec.allowed_tools:
        raise ValueError("tool is not allowed by this task contract")
    if name == "read_file":
        return read_file(root, args["path"])
    if name == "apply_patch":
        return apply_patch(root, args["unified_diff"], task_spec.write_scope)
    if name == "run_check":
        return check(root, args["check_id"])
    if name == "git_diff":
        result = subprocess.run(["git", "diff", "--no-ext-diff"], cwd=root, text=True, capture_output=True, timeout=15)
        return result.stdout[-12000:]
    raise ValueError("tool not allowlisted")


def run(root, task, model):
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY missing")
    if not task.strip() or len(task) > MAX_TASK_CHARS:
        raise ValueError("task length invalid")
    from aiopt.automation import RiskLevel, TaskSpec, TaskStatus, UsageLedger, transition
    task_spec = TaskSpec(
        task_id="openai-" + hashlib.sha256(task.encode("utf-8")).hexdigest()[:16],
        topic="platform",
        objective=task.strip(),
        acceptance_criteria=(
            "Inspect relevant repository files before editing.",
            "Keep all proposed changes inside src/, tests/, or docs/.",
            "Do not access credentials or modify workflows or dependency policy.",
            "Run the full deterministic test suite after the final patch.",
        ),
        allowed_tools=tuple(item["name"] for item in TOOLS),
        write_scope=("src/", "tests/", "docs/"),
        budget_limit_usd=0.0,
        timeout_seconds=1800,
        max_attempts=1,
        risk_level=RiskLevel.LOW,
        approval_required=True,
    )
    task_spec.validate()
    for status in (TaskStatus.VALIDATED, TaskStatus.PLANNED, TaskStatus.RUNNING):
        task_spec = transition(task_spec, status)
    status = subprocess.run(["git", "status", "--porcelain"], cwd=root, text=True, capture_output=True, timeout=10)
    if status.returncode or status.stdout.strip():
        raise RuntimeError("working tree must be clean")
    from openai import OpenAI
    client = OpenAI(timeout=60, max_retries=1)
    response = client.responses.create(model=model, instructions=INSTRUCTIONS, input=f"Task: {task_spec.objective}\nWrite scope: src/, tests/, docs/.\nAcceptance: inspect first; make one minimal change; run tests after the final patch; stop for human review.", tools=TOOLS, max_output_tokens=MAX_OUTPUT_TOKENS)
    ledger = UsageLedger(budget_tokens=30000)
    calls = 0
    tests_passed = False
    for turn_index in range(MAX_MODEL_TURNS):
        usage = getattr(response, "usage", None)
        function_calls = [item for item in response.output if getattr(item, "type", None) == "function_call"]
        input_tokens, output_tokens, cached_tokens = _usage_counts(usage)
        projected_total = ledger.total_tokens + input_tokens + output_tokens
        print(json.dumps({
            "event": "usage", "turn": turn_index + 1,
            "input_tokens": input_tokens, "output_tokens": output_tokens,
            "cached_input_tokens": cached_tokens,
            "projected_total_tokens": projected_total,
            "budget_tokens": ledger.budget_tokens,
        }, sort_keys=True), file=sys.stderr)
        if projected_total > ledger.budget_tokens:
            raise RuntimeError(
                f"token budget would be exceeded on turn {turn_index + 1}: "
                f"{projected_total}/{ledger.budget_tokens} tokens"
            )
        ledger.record(
            child_task_id=task_spec.task_id,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cached_input_tokens=cached_tokens,
            tool_calls=len(function_calls),
        )
        if not function_calls:
            if not tests_passed:
                raise RuntimeError("no successful full test-suite run after the final patch; artifact requires review")
            task_spec = transition(task_spec, TaskStatus.VERIFYING)
            task_spec = transition(task_spec, TaskStatus.AWAITING_REVIEW, verification_passed=True)
            return (getattr(response, "output_text", "") or "No final text.") + "\n\nUsage: " + json.dumps(ledger.snapshot(), sort_keys=True) + "\nTask status: awaiting_review. Human approval is required; no commit or merge was performed."
        outputs = []
        for item in function_calls:
            calls += 1
            if calls > MAX_TOOL_CALLS:
                raise RuntimeError("tool-call ceiling reached")
            try:
                result = tool(root, item.name, json.loads(item.arguments), task_spec)
                if item.name == "apply_patch" and result.startswith("Patch applied"):
                    tests_passed = False
                elif item.name == "run_check" and json.loads(item.arguments).get("check_id") == "tests":
                    tests_passed = _successful_test_check(result)
            except Exception as exc:
                result = json.dumps({"error": str(exc)})
            outputs.append({"type": "function_call_output", "call_id": item.call_id, "output": result[:MAX_READ_CHARS]})
        if turn_index == MAX_MODEL_TURNS - 1:
            raise RuntimeError("model-turn ceiling reached; no additional API request was issued")
        response = client.responses.create(model=model, instructions=INSTRUCTIONS, previous_response_id=response.id, input=outputs, tools=TOOLS, max_output_tokens=MAX_OUTPUT_TOKENS)
    raise RuntimeError("model-turn ceiling reached")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True)
    parser.add_argument("--model", default=os.getenv("OPENAI_MODEL", "gpt-6-luna"))
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        print(run(root, args.task, args.model))
        print("\n--- DIFF ---\n" + subprocess.run(["git", "diff", "--no-ext-diff"], cwd=root, text=True, capture_output=True, timeout=15).stdout[-12000:])
        return 0
    except Exception as exc:
        print("Runner stopped safely: " + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
