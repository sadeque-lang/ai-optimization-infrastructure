# Research intelligence adapter

## Purpose

The adapter connects the existing collector's SQLite output to the shared task
contract without replacing the collector. It converts collected records into
topic-routed, source-linked review candidates and proposes follow-up review
tasks.

## Current behavior

- Reads the collector's `items` table in SQLite read-only mode.
- Normalizes URLs using the collector's existing canonicalization function.
- Removes duplicate canonical URLs from the review batch.
- Applies deterministic keyword routing to `ai_research`, `computer_vision`,
  `roblox`, `steam`, and `platform`.
- Preserves title, publisher/source, source URL, collection date, snippet,
  discovery tier/score, and recorded signals.
- Writes a Markdown review queue, JSON candidate snapshot, and JSONL proposed
  review tasks to a separate output directory.

## Run locally

After a collector run has created `data/research.sqlite3`:

```python
from aiopt.automation.research import load_candidates, write_review_bundle

candidates = load_candidates("data/research.sqlite3", limit=500)
paths = write_review_bundle(candidates, "reports/research-review")
print(paths)
```

## Trust and safety boundaries

- Topic routing is deterministic keyword classification, not model reasoning.
- Discovery tier/score values are heuristic collector metadata, not verified
  evidence grades.
- The adapter does not extract or invent factual claims. It preserves the
  publisher's title and snippet as unverified source material.
- Proposed tasks are review proposals, not executed tasks. They have no
  allowed tools and require human approval.
- The source database is opened read-only; review artifacts are written
  separately.
- No network access, model calls, external account actions, auto-commit,
  publication, or source-trust promotion occurs.

## Acceptance criteria

- Missing database and invalid limits fail clearly.
- Invalid or incomplete source records are rejected.
- URLs are normalized and duplicate URLs are removed.
- Every candidate has a source URL and explicit unverified status.
- Output artifacts preserve provenance and label all records as candidates.
- Tests verify the database is not mutated.
