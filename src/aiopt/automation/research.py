"""Deterministic, source-preserving research adapter for collector snapshots.

This module does not generate factual claims or promote source trust. It turns
existing collector records into topic-routed review candidates and follow-up
task proposals.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import urlsplit

from aiopt.collector import normalize_url

_TOPIC_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("computer_vision", re.compile(
        r"\b(computer vision|object detection|segmentation|ocr|image recognition|"
        r"image classification|pose estimation|visual tracking|depth estimation|"
        r"vision-language|video analytics)\b", re.I)),
    ("roblox", re.compile(r"\b(roblox|luau|rojo)\b", re.I)),
    ("steam", re.compile(r"\b(steamworks|steam|godot[- ]?steam|co[- ]?op|friendslop|multiplayer|matchmaking)\b", re.I)),
    ("platform", re.compile(
        r"\b(github actions|ci/cd|devops|deployment|observability|workflow automation|"
        r"vercel|infrastructure as code)\b", re.I)),
)


@dataclass(frozen=True, slots=True)
class ResearchCandidate:
    candidate_id: str
    collected_date: str
    topic: str
    title: str
    source_name: str
    source_url: str
    summary: str
    discovery_tier: int
    discovery_score: int
    evidence_signals: str
    review_status: str = "candidate_unverified"


def classify_topic(title: str, summary: str = "", source_name: str = "") -> str:
    """Classify by explicit, deterministic topic rules; unknowns stay AI research."""
    text = f"{title} {summary} {source_name}"
    for topic, pattern in _TOPIC_RULES:
        if pattern.search(text):
            return topic
    return "ai_research"


def _candidate_id(url: str) -> str:
    return "research-" + hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]


def _validate_record(row: tuple) -> ResearchCandidate:
    date, tier, score, source, title, url, summary, signals = row
    if not isinstance(title, str) or not title.strip():
        raise ValueError("research record has an empty title")
    if not isinstance(url, str):
        raise ValueError("research record has no source URL")
    canonical = normalize_url(url)
    parsed = urlsplit(canonical)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError(f"invalid source URL: {url!r}")
    if not isinstance(tier, int) or tier not in (1, 2, 3):
        raise ValueError(f"invalid discovery tier for {url}")
    if not isinstance(score, int):
        raise ValueError(f"invalid discovery score for {url}")
    title = title.strip()
    summary = (summary or "").strip()
    source = (source or "").strip()
    return ResearchCandidate(
        candidate_id=_candidate_id(canonical),
        collected_date=str(date or ""),
        topic=classify_topic(title, summary, source),
        title=title,
        source_name=source,
        source_url=canonical,
        summary=summary[:1200],
        discovery_tier=tier,
        discovery_score=score,
        evidence_signals=str(signals or ""),
    )


def load_candidates(database: str | Path, limit: int = 500) -> list[ResearchCandidate]:
    """Read collector records without changing the database."""
    if limit < 1:
        raise ValueError("limit must be positive")
    path = Path(database).resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    uri = path.as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as connection:
        rows = connection.execute(
            """SELECT date_collected, tier, score, source, title, url, summary, signals
               FROM items ORDER BY date_collected DESC, score DESC, title LIMIT ?""",
            (limit,),
        ).fetchall()
    candidates: list[ResearchCandidate] = []
    seen: set[str] = set()
    for row in rows:
        candidate = _validate_record(row)
        if candidate.source_url not in seen:
            candidates.append(candidate)
            seen.add(candidate.source_url)
    return candidates


def build_follow_up_task(candidate: ResearchCandidate) -> dict:
    """Create a review proposal; it is not an executable or approved task."""
    return {
        "task_id": candidate.candidate_id,
        "topic": candidate.topic,
        "objective": f"Review and verify research candidate: {candidate.title}",
        "acceptance_criteria": [
            "Open and inspect the original source",
            "Record the supported claim and exact source location",
            "Check publication date and primary-source status",
            "Mark the candidate verified, rejected, or needs_more_evidence",
        ],
        "source_url": candidate.source_url,
        "allowed_tools": [],
        "write_scope": ["reports/research-review/"],
        "risk_level": "low",
        "approval_required": True,
        "status": "queued",
        "review_status": candidate.review_status,
    }


def render_review_digest(candidates: list[ResearchCandidate]) -> str:
    """Render source-linked candidates without presenting summaries as verified claims."""
    lines = [
        "# Research intelligence review queue",
        "",
        f"Candidates: {len(candidates)}",
        "",
        "> All entries are unverified discovery candidates. Discovery tiers and scores",
        "> are collector heuristics, not evidence grades. Summaries are source snippets,",
        "> not independently checked claims.",
        "",
    ]
    topics = sorted({item.topic for item in candidates})
    for topic in topics:
        items = [item for item in candidates if item.topic == topic]
        lines.extend([f"## {topic.replace('_', ' ').title()}", ""])
        for item in items:
            lines.extend([
                f"### {item.title}",
                f"- Status: {item.review_status}",
                f"- Collected: {item.collected_date or 'unknown'}",
                f"- Publisher/source: {item.source_name or 'unknown'}",
                f"- Discovery tier/score: {item.discovery_tier}/{item.discovery_score}",
                f"- Signals: {item.evidence_signals or 'none recorded'}",
                f"- Source: {item.source_url}",
                f"- Snippet: {item.summary or 'No summary supplied'}",
                "",
            ])
    return "\n".join(lines)


def write_review_bundle(candidates: list[ResearchCandidate], output_dir: str | Path) -> dict[str, str]:
    """Write review-only artifacts; never writes into the collector database."""
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    digest_path = root / "research_review_queue.md"
    candidates_path = root / "research_candidates.json"
    tasks_path = root / "proposed_review_tasks.jsonl"
    digest_path.write_text(render_review_digest(candidates), encoding="utf-8")
    candidates_path.write_text(
        json.dumps([asdict(item) for item in candidates], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    tasks_path.write_text(
        "".join(json.dumps(build_follow_up_task(item), ensure_ascii=False) + "\n" for item in candidates),
        encoding="utf-8",
    )
    return {
        "digest": str(digest_path),
        "candidates": str(candidates_path),
        "tasks": str(tasks_path),
    }
