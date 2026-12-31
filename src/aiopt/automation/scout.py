"""Isolated, deterministic research-scout process adapter.

The worker receives only a bounded candidate batch over stdin, runs in a fresh
temporary working directory with a minimal environment, and returns JSON over
stdout. This is process/context isolation, not an OS security sandbox: callers
must still run it in a suitably restricted host/container for hostile workloads.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Iterable

MAX_BATCH_BYTES = 2_000_000
MAX_CANDIDATES = 500
WORKER = Path(__file__).with_name("scout_worker.py")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run_research_scout(candidates: Iterable[object], output_dir: str | Path,
                       *, timeout_seconds: int = 30) -> dict:
    """Run one read-only scout child and persist a provenance-linked handoff."""
    from dataclasses import asdict, is_dataclass

    if timeout_seconds < 1 or timeout_seconds > 300:
        raise ValueError("timeout_seconds must be between 1 and 300")
    records = [asdict(item) if is_dataclass(item) else item for item in candidates]
    if len(records) > MAX_CANDIDATES:
        raise ValueError("candidate count exceeds scout limit")
    payload = json.dumps({"candidates": records}, ensure_ascii=False, separators=(",", ":"))
    encoded = payload.encode("utf-8")
    if len(encoded) > MAX_BATCH_BYTES:
        raise ValueError("scout input exceeds size limit")

    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="aiopt-scout-") as cwd:
        env = {"PATH": os.environ.get("PATH", ""), "PYTHONIOENCODING": "utf-8",
               "PYTHONDONTWRITEBYTECODE": "1"}
        completed = subprocess.run(
            [sys.executable, "-I", str(WORKER)], input=payload, text=True,
            capture_output=True, cwd=cwd, env=env, timeout=timeout_seconds,
            check=False,
        )
    elapsed_ms = round((time.monotonic() - started) * 1000, 3)
    if completed.returncode != 0:
        raise RuntimeError("research scout worker failed: " + completed.stderr[-2000:])
    try:
        result = json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("research scout returned invalid JSON") from exc
    if result.get("schema_version") != 1 or not isinstance(result.get("results"), list):
        raise RuntimeError("research scout handoff schema mismatch")
    if len(result["results"]) != len(records):
        raise RuntimeError("research scout result count mismatch")
    for record in result["results"]:
        if record.get("review_status") != "candidate_unverified":
            raise RuntimeError("scout attempted trust-state promotion")

    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    artifact = {
        "schema_version": 1,
        "agent_role": "research_scout",
        "execution_mode": "isolated_subprocess",
        "is_os_sandbox": False,
        "input_sha256": _sha256(encoded),
        "result_sha256": _sha256(completed.stdout.encode("utf-8")),
        "results": result["results"],
        "usage": {
            "candidate_count": len(records),
            "input_bytes": len(encoded),
            "output_bytes": len(completed.stdout.encode("utf-8")),
            "wall_time_ms": elapsed_ms,
            "process_invocations": 1,
            "tool_calls": 0,
            "provider_input_tokens": None,
            "provider_output_tokens": None,
            "provider_cost_usd": None,
        },
        "review_status": "candidate_unverified",
    }
    path = root / "research_scout_handoff.json"
    path.write_text(json.dumps(artifact, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {"artifact": str(path), "result_count": len(result["results"]),
            "usage": artifact["usage"], "review_status": artifact["review_status"]}
