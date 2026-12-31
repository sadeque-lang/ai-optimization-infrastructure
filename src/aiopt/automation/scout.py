"""Isolated, deterministic research-scout process adapter.

The worker receives a bounded UTF-8 JSON batch over stdin, runs in a fresh
temporary working directory with a minimal environment, and returns JSON over
stdout. This is process/context isolation, not an OS security sandbox.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from dataclasses import fields, is_dataclass
from pathlib import Path
from typing import Iterable, Mapping

MAX_BATCH_BYTES = 2_000_000
MAX_CANDIDATES = 500
# JSON escaping can expand a character to six bytes (e.g. \\u0000).
MAX_STRING_CHARS = MAX_BATCH_BYTES // 6
WORKER = Path(__file__).with_name("scout_worker.py")
_JSON_ENCODER = json.JSONEncoder(ensure_ascii=False, separators=(",", ":"))


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _record_mapping(item: object) -> Mapping:
    if isinstance(item, Mapping):
        return item
    if is_dataclass(item) and not isinstance(item, type):
        return {field.name: getattr(item, field.name) for field in fields(item)}
    raise TypeError("each scout candidate must be a mapping or dataclass instance")


def _validate_string_bounds(value: object) -> None:
    """Reject huge strings before JSONEncoder allocates an escaped copy."""
    pending = [value]
    seen: set[int] = set()
    while pending:
        current = pending.pop()
        if isinstance(current, str):
            if len(current) > MAX_STRING_CHARS:
                raise ValueError("scout input exceeds size limit")
        elif isinstance(current, Mapping):
            identity = id(current)
            if identity in seen:
                continue
            seen.add(identity)
            pending.extend(current.keys())
            pending.extend(current.values())
        elif isinstance(current, (list, tuple)):
            identity = id(current)
            if identity in seen:
                continue
            seen.add(identity)
            pending.extend(current)


def _encode_bounded_batch(candidates: Iterable[object]) -> tuple[bytes, int]:
    """Encode incrementally and stop at the item/byte cap before building a full payload."""
    iterator = iter(candidates)
    chunks = [b'{"candidates":[' ]
    size = len(chunks[0])
    count = 0
    for item in iterator:
        if count >= MAX_CANDIDATES:
            raise ValueError("candidate count exceeds scout limit")
        prefix = b"," if count else b""
        if size + len(prefix) > MAX_BATCH_BYTES:
            raise ValueError("scout input exceeds size limit")
        chunks.append(prefix)
        size += len(prefix)
        record = _record_mapping(item)
        _validate_string_bounds(record)
        for piece in _JSON_ENCODER.iterencode(record):
            encoded_piece = piece.encode("utf-8")
            if size + len(encoded_piece) + 2 > MAX_BATCH_BYTES:
                raise ValueError("scout input exceeds size limit")
            chunks.append(encoded_piece)
            size += len(encoded_piece)
        count += 1
    chunks.append(b"]}")
    payload = b"".join(chunks)
    if len(payload) > MAX_BATCH_BYTES:
        raise ValueError("scout input exceeds size limit")
    return payload, count


def _child_environment(source: Mapping[str, str] | None = None,
                       *, platform: str | None = None) -> dict[str, str]:
    """Forward only runtime essentials; retain Windows variables required by Python."""
    source = os.environ if source is None else source
    platform = os.name if platform is None else platform
    keys = ["PATH"]
    if platform == "nt":
        keys.extend(["SYSTEMROOT", "WINDIR", "SYSTEMDRIVE", "TEMP", "TMP"])
    return {key: source[key] for key in keys if source.get(key)}


def run_research_scout(candidates: Iterable[object], output_dir: str | Path,
                       *, timeout_seconds: int = 30) -> dict:
    """Run one read-only scout child and persist a provenance-linked handoff."""
    if timeout_seconds < 1 or timeout_seconds > 300:
        raise ValueError("timeout_seconds must be between 1 and 300")
    encoded = _encode_bounded_batch(candidates)

    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="aiopt-scout-") as cwd:
        completed = subprocess.run(
            [sys.executable, "-I", str(WORKER)],
            input=encoded[0], capture_output=True, cwd=cwd,
            env=_child_environment(), timeout=timeout_seconds, check=False,
        )
    elapsed_ms = round((time.monotonic() - started) * 1000, 3)
    if completed.returncode != 0:
        error = completed.stderr.decode("utf-8", errors="replace")
        raise RuntimeError("research scout worker failed: " + error[-2000:])
    try:
        output_text = completed.stdout.decode("utf-8")
        result = json.loads(output_text)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("research scout returned invalid UTF-8 JSON") from exc
    if not isinstance(result, dict) or result.get("schema_version") != 1 or not isinstance(result.get("results"), list):
        raise RuntimeError("research scout handoff schema mismatch")
    if len(result["results"]) != encoded[1]:
        raise RuntimeError("research scout result count mismatch")
    for record in result["results"]:
        if not isinstance(record, dict) or record.get("review_status") != "candidate_unverified":
            raise RuntimeError("scout attempted trust-state promotion")

    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    artifact = {
        "schema_version": 1,
        "agent_role": "research_scout",
        "execution_mode": "isolated_subprocess",
        "is_os_sandbox": False,
        "input_sha256": _sha256(encoded[0]),
        "result_sha256": _sha256(completed.stdout),
        "results": result["results"],
        "usage": {
            "candidate_count": encoded[1],
            "input_bytes": len(encoded[0]),
            "output_bytes": len(completed.stdout),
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
