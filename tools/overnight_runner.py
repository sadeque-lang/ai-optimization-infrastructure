#!/usr/bin/env python3
"""Bounded, resumable overnight task runner for Claude Code CLI.

This runner intentionally supports Claude Code only. The OpenAI Responses API
snippet in the original draft generated text but had no repository tools, so it
could not safely perform autonomous file edits or verification.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

if os.name == "nt":
    import msvcrt
else:
    import fcntl

ROOT = Path(__file__).resolve().parent
QUEUE_FILE = ROOT / "tasks_queue.md"
STATUS_FILE = ROOT / "STATUS.md"
BLOCKED_FILE = ROOT / "tasks_blocked.md"
REPORT_FILE = ROOT / "MORNING_REPORT.md"
LOCK_FILE = ROOT / ".overnight_runner.lock"
MAX_RUNS = 12
SLEEP_SECONDS = 1800
RUN_TIMEOUT_SECONDS = 1800
MAX_BUDGET_USD = "2.00"

PROMPT = """You are executing one bounded task from this repository queue.
Read tools/STATUS.md and tools/tasks_queue.md, then select exactly the first unchecked task.
Do not work on any other queue item.
If the task is ambiguous, unsafe, or outside the repository scope, move it to
tasks_blocked.md with a precise reason, remove it from the active queue, and
stop without guessing.
Make the smallest useful patch. Never run destructive commands, delete user
data, force-push, publish a game, change account permissions, or spend money.
Run relevant tests and static checks. If verification fails, make at most one
repair attempt and rerun the checks. If it still fails, revert only your own
uncommitted changes for this task, record the failure in tasks_blocked.md,
remove the blocked task from the active queue, and stop.
On success, remove only the completed task, update STATUS.md, and append three
bullets to MORNING_REPORT.md: Completed, Blocked/Skipped, Next Up.
Do not claim checks passed unless you actually ran them. Preserve existing
unrelated changes and report exact commands and outcomes.
"""

def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def init_files() -> None:
    if not QUEUE_FILE.exists():
        QUEUE_FILE.write_text(
            "# Overnight task queue\n\n"
            "- [ ] Review CI workflow configuration and document missing or weak checks.\n"
            "- [ ] Run Python compile and unit tests; fix only reproducible failures.\n"
            "- [ ] Audit Roblox starter template and document missing automated checks.\n",
            encoding="utf-8",
        )
    defaults = {
        STATUS_FILE: "# Overnight runner status\n\nNot started.\n",
        BLOCKED_FILE: "# Blocked tasks\n\n",
        REPORT_FILE: "# Morning report\n\n",
    }
    for path, content in defaults.items():
        if not path.exists():
            path.write_text(content, encoding="utf-8")

def queue_items() -> list[str]:
    return [
        line.strip() for line in QUEUE_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip().startswith("- [ ]")
    ]

def run_one(budget: str, timeout: int) -> int:
    if not shutil.which("claude"):
        raise RuntimeError("Claude Code CLI ('claude') is not installed or not on PATH.")
    cmd = [
        "claude", "-p", PROMPT,
        "--allowedTools",
        "Read,Write,Edit,Bash(git status:*),Bash(git diff:*),"
        "Bash(python -m compileall:*),Bash(python -m unittest:*),"
        "Bash(pytest:*),Bash(ruff:*)",
        "--max-budget-usd", budget,
        "--output-format", "json",
    ]
    completed = subprocess.run(
        cmd, cwd=ROOT.parent, text=True, capture_output=True, timeout=timeout, check=False
    )
    with (ROOT / "overnight.log").open("a", encoding="utf-8") as log:
        log.write(f"\n[{now()}] exit={completed.returncode}\n")
        log.write(completed.stdout[-20000:])
        if completed.stderr:
            log.write("\nSTDERR:\n" + completed.stderr[-10000:])
    if completed.returncode != 0:
        raise RuntimeError(
            f"Claude CLI exited {completed.returncode}; inspect overnight.log."
        )
    return completed.returncode

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-runs", type=int, default=MAX_RUNS)
    parser.add_argument("--sleep-seconds", type=int, default=SLEEP_SECONDS)
    parser.add_argument("--timeout-seconds", type=int, default=RUN_TIMEOUT_SECONDS)
    parser.add_argument("--max-budget-usd", default=MAX_BUDGET_USD)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.max_runs < 1 or args.sleep_seconds < 0 or args.timeout_seconds < 1:
        parser.error("run count/timeout must be positive; sleep cannot be negative")
    init_files()
    with LOCK_FILE.open("w", encoding="utf-8") as lock:
        try:
            if os.name == "nt":
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except (BlockingIOError, OSError):
            print("Another overnight runner already holds the lock.", file=sys.stderr)
            return 2
        items = queue_items()
        if not items:
            print("Queue is empty; nothing to run.")
            return 0
        if args.dry_run:
            print(json.dumps({
                "root": str(ROOT), "provider": "claude-cli",
                "queued_tasks": items, "max_runs": args.max_runs,
                "sleep_seconds": args.sleep_seconds,
                "timeout_seconds": args.timeout_seconds,
                "per_run_budget_usd": args.max_budget_usd,
                "cli_available": bool(shutil.which("claude")),
            }, indent=2))
            return 0
        for iteration in range(1, args.max_runs + 1):
            if not queue_items():
                print(f"[{now()}] Queue empty; stopping.")
                break
            print(f"[{now()}] Run {iteration}/{args.max_runs}", flush=True)
            before = queue_items()
            try:
                run_one(args.max_budget_usd, args.timeout_seconds)
                after = queue_items()
                if len(after) != len(before) - 1:
                    raise RuntimeError(
                        "Expected exactly one queue item to be completed or blocked; "
                        f"queue count changed from {len(before)} to {len(after)}. "
                        "Stopping to prevent duplicate or skipped work."
                    )
            except Exception as exc:
                with BLOCKED_FILE.open("a", encoding="utf-8") as blocked:
                    blocked.write(f"- [{now()}] Runner error: {exc}\n")
                with REPORT_FILE.open("a", encoding="utf-8") as report:
                    report.write(
                        f"\n## {now()}\n- Completed: none\n"
                        f"- Blocked/Skipped: runner stopped: {exc}\n"
                        f"- Next Up: resolve runner prerequisites and resume.\n"
                    )
                return 1
            if iteration < args.max_runs and queue_items():
                time.sleep(args.sleep_seconds)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
