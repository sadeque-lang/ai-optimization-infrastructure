#!/usr/bin/env python3
"""Build a compact, deterministic project context and retain rolling full-file backups.

No network calls, model calls, or secret access. The detailed source documents
remain authoritative; this file is a compact handoff generated from those sources.
"""
from __future__ import annotations

import argparse
import hashlib
import posixpath
import re
from datetime import datetime, timezone
from pathlib import Path

MASTER_NAME = "AI_Optimization_Infrastructure_Unified_Master.md"
ORIGINAL_BACKUP_NAME = "original-full-master.md"
LEGACY_ORIGINAL_BACKUP_NAME = "master-context-20261231T191233Z.md"
GENERATOR_VERSION = "3"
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
    digest.update(f"generator-version:{GENERATOR_VERSION}".encode("utf-8"))
    digest.update(b"\\0")
    generator_path = Path(__file__).resolve()
    digest.update(generator_path.read_bytes())
    digest.update(b"\\0")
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


def section_body(text: str, heading: str, limit: int) -> str:
    value = section(text, heading, limit)
    if value.startswith(heading + "\n"):
        return value.split("\n", 1)[1].strip()
    return value


def current_status_excerpt(history: str, limit: int = 5600) -> str:
    """Prefer the maintained current-state block over stale historical entries."""
    value = section(history, "## Current status (maintained)", 100000)
    if not value:
        value = "\\n".join(history.splitlines()[-100:])
    return compact_excerpt(value, limit)


def compact_excerpt(text: str, limit: int) -> str:
    """Keep complete source lines when trimming long excerpts."""
    text = text.strip()
    if len(text) <= limit:
        return text
    lines = text.splitlines()
    marker = "… middle omitted; full source remains versioned …"
    first_budget = int((limit - len(marker) - 4) * 0.58)
    last_budget = max(0, limit - first_budget - len(marker) - 4)
    first_lines: list[str] = []
    used = 0
    for line in lines:
        extra = len(line) + (1 if first_lines else 0)
        if used + extra > first_budget:
            break
        first_lines.append(line)
        used += extra
    last_lines: list[str] = []
    used = 0
    for line in reversed(lines[len(first_lines):]):
        extra = len(line) + (1 if last_lines else 0)
        if used + extra > last_budget:
            break
        last_lines.append(line)
        used += extra
    last_lines.reverse()
    parts = ["\n".join(first_lines), marker, "\n".join(last_lines)]
    return "\n\n".join(part for part in parts if part).strip()


def rewrite_root_relative_links(text: str, source_path: str) -> str:
    """Rewrite relative Markdown links from a source document to repo-root paths."""
    pattern = re.compile(r"(\]\()([^\s)]+)([^)]*\))")

    def replace(match: re.Match[str]) -> str:
        target = match.group(2)
        if target.startswith(("#", "/", "//")) or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            return match.group(0)
        path, separator, suffix = target.partition("#")
        if "?" in path:
            path, query = path.split("?", 1)
            suffix = "?" + query + (separator + suffix if separator else "")
        else:
            suffix = separator + suffix if separator else ""
        normalized = posixpath.normpath(posixpath.join(posixpath.dirname(source_path), path))
        if normalized == ".." or normalized.startswith("../"):
            return match.group(0)
        return match.group(1) + normalized + suffix + match.group(3)

    return pattern.sub(replace, text)


def historical_audit_excerpt(text: str, limit: int = 4200) -> str:
    excerpt = compact_excerpt(text, limit)
    return re.sub(
        r"\*\*Current main snapshot after PR #[^*]*:\*\*",
        "**Historical main snapshot at audit time:**",
        excerpt,
        flags=re.I,
    )


def build_document(root: Path, source_digest: str, generated_at: str, commit_sha: str) -> str:
    master = (root / SOURCE_FILES[0]).read_text(encoding="utf-8")
    history = (root / SOURCE_FILES[1]).read_text(encoding="utf-8")
    audit = (root / SOURCE_FILES[2]).read_text(encoding="utf-8")
    roadmap = (root / SOURCE_FILES[3]).read_text(encoding="utf-8")
    adapter = (root / SOURCE_FILES[4]).read_text(encoding="utf-8")
    roblox = (root / SOURCE_FILES[5]).read_text(encoding="utf-8")
    steam = (root / SOURCE_FILES[6]).read_text(encoding="utf-8")
    cv = (root / SOURCE_FILES[7]).read_text(encoding="utf-8")
    latest_history = "\n".join(history.splitlines()[-100:])
    parts = [
        "# AI Optimization Infrastructure — Unified Master Context",
        "",
        "**Purpose:** compact, evidence-led handoff for the Workflow project.",
        "**Repository:** https://github.com/sadeque-lang/ai-optimization-infrastructure",
        "**Live portal:** https://ai-optimization-field-guide.vercel.app",
        f"**Generated (UTC):** {generated_at}",
        f"**Source revision:** `{commit_sha or 'not supplied'}`",
        f"**Input SHA-256:** `{source_digest}`",
        "",
        "> This file is a compact navigation and handoff snapshot, not the complete project record. Detailed source documents listed below remain authoritative. The compactor uses deterministic extraction; it does not call an AI model or verify source claims.",
        "",
        "## Mission",
        rewrite_root_relative_links(section_body(master, "## Mission", 2200), SOURCE_FILES[0]),
        "",
        "## Architecture",
        rewrite_root_relative_links(section(master, "## Six-layer optimization blueprint", 3600), SOURCE_FILES[0]),
        "",
        "## Implemented systems and boundaries",
        rewrite_root_relative_links(section(master, "## Existing implementation map", 4200), SOURCE_FILES[0]),
        "",
        "## Current repository audit",
        rewrite_root_relative_links(historical_audit_excerpt(audit, 4200), SOURCE_FILES[2]),
        "",
        "## Current verified status",
        rewrite_root_relative_links(compact_excerpt(latest_history, 5600), SOURCE_FILES[1]),
        "",
        "## Delivery roadmap",
        rewrite_root_relative_links(compact_excerpt(roadmap, 3000), SOURCE_FILES[3]),
        "",
        "## Domain workstreams",
        "### Research collector and adapter",
        rewrite_root_relative_links(compact_excerpt(adapter, 1800), SOURCE_FILES[4]),
        "### Roblox",
        rewrite_root_relative_links(compact_excerpt(roblox, 1800), SOURCE_FILES[5]),
        "### Steam / co-op",
        rewrite_root_relative_links(compact_excerpt(steam, 1800), SOURCE_FILES[6]),
        "### Computer Vision",
        rewrite_root_relative_links(compact_excerpt(cv, 1800), SOURCE_FILES[7]),
        "",
        "## Non-negotiable operating rules",
        "- Evidence first: distinguish discovery candidates, source-verified claims, tested integrations, and adopted systems.",
        "- Deterministic automation first; use agents only where measured value justifies extra cost and complexity.",
        "- Keep generated research as reviewable artifacts; do not bypass protected-main PR governance.",
        "- Require human approval for merges, production publishing, destructive actions, paid compute, and permission changes.",
        "- Never expose credentials in source, prompts, logs, or artifacts; use least-privilege secret stores.",
        "- Measure task quality, latency, tokens and cost. Do not claim token savings or end-to-end automation without evidence.",
        "- Keep Roblox, Steam and Computer Vision workflows explicitly separated from documentation-only or CI-only progress.",
        "",
        "## Source of truth and detailed references",
        *[f"- `{path}`" for path in SOURCE_FILES],
        "- [Documentation index](docs/README.md)",
        "- [Context compaction and backup runbook](docs/operations/CONTEXT_COMPACTION_AND_BACKUPS.md)",
        "- [GitHub Actions compaction workflow](.github/workflows/context-compaction.yml)",
        "- [Project history](docs/operations/PROJECT_HISTORY_AND_AUDIT.md)",
        "- [Live portal](https://ai-optimization-field-guide.vercel.app)",
        "",
        "## Backup and update policy",
        "- GitHub Actions checks the source digest every 15 minutes (best-effort), on relevant main-branch documentation pushes, and on manual dispatch.",
        "- When sources change, the previous full master file is backed up before this compact file is regenerated.",
        "- The original full master is kept permanently as `backups/master-context/original-full-master.md`; five dated compact snapshots are retained by default. Manual dispatch can override only the rolling compact-snapshot count. Git history is the longer-term audit trail.",
        "- The workflow opens a PR; it never pushes to protected main, auto-merges, or deploys production.",
        "- To change project facts, edit the detailed source documents and let compaction regenerate this file. Do not hand-edit generated output.",
        "",
    ]
    return "\n".join(part for part in parts if part is not None).strip() + "\n"


def previous_digest(current: str) -> str | None:
    match = re.search(r"^\*\*Input SHA-256:\*\* `([0-9a-f]{64})`$", current, re.M)
    return match.group(1) if match else None


def rotate_backups(backup_dir: Path, keep: int) -> bool:
    """Prune dated backups even when the source digest has not changed."""
    if not backup_dir.exists():
        return False
    backups = sorted(
        (path for path in backup_dir.glob("master-context-*.md") if path.name != ORIGINAL_BACKUP_NAME),
        key=lambda p: p.name,
        reverse=True,
    )
    removed = False
    for stale in backups[keep:]:
        stale.unlink()
        removed = True
    return removed


def update(root: Path, keep: int = 5, now: datetime | None = None, commit_sha: str = "") -> bool:
    if keep < 1:
        raise ValueError("Backup retention must be at least one")
    master_path = root / MASTER_NAME
    if not master_path.is_file():
        raise FileNotFoundError(f"Master context file is missing: {MASTER_NAME}")
    digest = digest_sources(root)
    backup_dir = root / "backups" / "master-context"
    backup_dir.mkdir(parents=True, exist_ok=True)
    current = master_path.read_text(encoding="utf-8")
    original_backup = backup_dir / ORIGINAL_BACKUP_NAME
    if not original_backup.exists():
        legacy_original = backup_dir / LEGACY_ORIGINAL_BACKUP_NAME
        existing_dated = list(backup_dir.glob("master-context-*.md"))
        if legacy_original.is_file():
            original_backup.write_bytes(legacy_original.read_bytes())
        elif existing_dated:
            raise FileNotFoundError(
                "Permanent original master backup is missing and the legacy original is unavailable; refusing to rotate backups"
            )
        else:
            original_backup.write_text(current, encoding="utf-8")
    retention_changed = rotate_backups(backup_dir, keep)
    if previous_digest(current) == digest:
        return retention_changed
    instant = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    updated = build_document(root, digest, instant.strftime("%Y-%m-%d %H:%M:%S"), commit_sha)
    if updated == current:
        return retention_changed
    stamp = instant.strftime("%Y%m%dT%H%M%SZ")
    backup = backup_dir / f"master-context-{stamp}.md"
    if backup.exists():
        backup = backup_dir / f"master-context-{stamp}-{hashlib.sha256(current.encode()).hexdigest()[:8]}.md"
    backup.write_text(current, encoding="utf-8")
    master_path.write_text(updated, encoding="utf-8")
    rotate_backups(backup_dir, keep)
    return True

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--keep", type=int, default=5)
    parser.add_argument("--commit-sha", default="")
    args = parser.parse_args()
    changed = update(args.repo_root.resolve(), keep=args.keep, commit_sha=args.commit_sha)
    print("Master context or backup retention changed; review PR required." if changed else "Context and backup retention unchanged; no PR required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
