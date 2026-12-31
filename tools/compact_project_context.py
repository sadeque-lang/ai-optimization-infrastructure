#!/usr/bin/env python3
"""Deterministically compact project context and keep a rolling backup set.

No network calls, model calls, or secret access. The generated block is based
only on versioned repository documents and is idempotent when inputs do not change.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path

MASTER_NAME = "AI_Optimization_Infrastructure_Unified_Master.md"
BEGIN = "<!-- AUTO-CONTEXT:BEGIN -->"
END = "<!-- AUTO-CONTEXT:END -->"
SOURCE_FILES = (
    "docs/architecture/AI_OPTIMIZATION_MASTER_BUNDLE.md",
    "docs/operations/PROJECT_HISTORY_AND_AUDIT.md",
    "docs/architecture/REPOSITORY_AUDIT.md",
    "docs/architecture/TOPIC_AUTOMATION_ROADMAP.md",
    "docs/research/ADAPTER_STATUS.md",
    "docs/game-development/ROBLOX_AUDIT.md",
    "docs/game-development/STEAM_AUDIT.md",
    "docs/computer-vision/COMPUTER_VISION_WORKFLOW.md",
)


def digest_sources(root: Path) -> str:
    digest = hashlib.sha256()
    for relative in SOURCE_FILES:
        path = root / relative
        if not path.is_file():
            raise FileNotFoundError(f"Required context source is missing: {relative}")
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def section(text: str, heading: str, limit: int = 2600) -> str:
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    if start is None:
        return ""
    level = len(heading.split(" ", 1)[0])
    end = len(lines)
    for i in range(start + 1, len(lines)):
        match = re.match(r"^(#{1,6})\s+", lines[i])
        if match and len(match.group(1)) <= level:
            end = i
            break
    value = "\n".join(lines[start:end]).strip()
    if len(value) > limit:
        value = value[:limit].rstrip() + "\n\n[Excerpt compacted; consult the linked source for the complete section.]"
    return value


def compact_excerpt(text: str, limit: int) -> str:
    text = text.strip()
    if len(text) <= limit:
        return text
    first = int(limit * 0.58)
    last = limit - first
    return text[:first].rstrip() + "\n\n[… middle omitted; full source remains versioned …]\n\n" + text[-last:].lstrip()


def build_block(root: Path, source_digest: str, generated_at: str, commit_sha: str) -> str:
    master = (root / SOURCE_FILES[0]).read_text(encoding="utf-8")
    history = (root / SOURCE_FILES[1]).read_text(encoding="utf-8")
    audit = (root / SOURCE_FILES[2]).read_text(encoding="utf-8")
    roadmap = (root / SOURCE_FILES[3]).read_text(encoding="utf-8")
    adapter = (root / SOURCE_FILES[4]).read_text(encoding="utf-8")
    roblox = (root / SOURCE_FILES[5]).read_text(encoding="utf-8")
    steam = (root / SOURCE_FILES[6]).read_text(encoding="utf-8")
    cv = (root / SOURCE_FILES[7]).read_text(encoding="utf-8")

    pieces = [
        BEGIN,
        "## Automated current context snapshot",
        f"- Generated (UTC): {generated_at}",
        f"- Source revision: `{commit_sha or 'not supplied'}`",
        f"- Input SHA-256: `{source_digest}`",
        "- Method: deterministic section extraction and bounded excerpts; no model inference or external network calls.",
        "",
        "### Mission and architecture",
        section(master, "## Mission", 1800),
        section(master, "## Six-layer optimization blueprint", 3200),
        "",
        "### Implemented systems and boundaries",
        section(master, "## Existing implementation map", 3600),
        "",
        "### Current repository audit",
        compact_excerpt(audit, 3600),
        "",
        "### Latest project history",
        compact_excerpt("\n".join(history.splitlines()[-95:]), 5200),
        "",
        "### Domain workstreams",
        "**Roadmap**",
        compact_excerpt(roadmap, 2600),
        "**Research adapter status**",
        compact_excerpt(adapter, 1500),
        "**Roblox**",
        compact_excerpt(roblox, 1500),
        "**Steam / co-op**",
        compact_excerpt(steam, 1500),
        "**Computer Vision**",
        compact_excerpt(cv, 1500),
        "",
        "### Operator rules",
        "- Treat discoveries as candidates until primary-source verification or reproducible tests support stronger status.",
        "- Keep generated research as reviewable artifacts; do not bypass protected-main PR governance.",
        "- Require human approval for merges, production publishing, destructive actions, paid compute, and permission changes.",
        "- Measure quality, latency, tokens and cost. Do not claim token savings or end-to-end automation without evidence.",
        "- Keep Roblox, Steam and Computer Vision workflows explicitly separated from documentation-only or CI-only progress.",
        "",
        "### Source documents",
        *[f"- `{path}`" for path in SOURCE_FILES],
        END,
    ]
    return "\n".join(piece for piece in pieces if piece is not None).strip() + "\n"


def replace_managed_block(current: str, block: str) -> str:
    if BEGIN in current and END in current:
        before, remainder = current.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        return before.rstrip() + "\n\n" + block + after
    return current.rstrip() + "\n\n" + block


def previous_digest(current: str) -> str | None:
    match = re.search(r"<!-- AUTO-CONTEXT:BEGIN -->.*?Input SHA-256: `([0-9a-f]{64})`", current, re.S)
    return match.group(1) if match else None


def update(root: Path, keep: int = 5, now: datetime | None = None, commit_sha: str = "") -> bool:
    if keep < 1:
        raise ValueError("Backup retention must be at least one")
    master_path = root / MASTER_NAME
    if not master_path.is_file():
        raise FileNotFoundError(f"Master context file is missing: {MASTER_NAME}")
    digest = digest_sources(root)
    current = master_path.read_text(encoding="utf-8")
    if previous_digest(current) == digest:
        return False

    timestamp = (now or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    block = build_block(root, digest, timestamp, commit_sha)
    updated = replace_managed_block(current, block)
    if updated == current:
        return False

    backup_dir = root / "backups" / "master-context"
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = (now or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup = backup_dir / f"master-context-{stamp}.md"
    if backup.exists():
        backup = backup_dir / f"master-context-{stamp}-{hashlib.sha256(current.encode()).hexdigest()[:8]}.md"
    backup.write_text(current, encoding="utf-8")
    master_path.write_text(updated, encoding="utf-8")

    backups = sorted(backup_dir.glob("master-context-*.md"), key=lambda p: p.name, reverse=True)
    for stale in backups[keep:]:
        stale.unlink()
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--keep", type=int, default=5)
    parser.add_argument("--commit-sha", default="")
    args = parser.parse_args()
    changed = update(args.repo_root.resolve(), keep=args.keep, commit_sha=args.commit_sha)
    print("Master context updated; rolling backup retained." if changed else "Context unchanged; no backup or PR required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
