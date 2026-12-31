# Task: Python Collector Bounded Bug

## Candidate prompt

Inspect the collector implementation and tests. Identify one real, bounded correctness or reliability defect in request retry behavior or feed ingestion. Propose the smallest safe fix and add regression tests. Do not rewrite unrelated modules or change the output schema.

## Files in scope

- `src/aiopt/collector.py`
- `tests/test_collector.py`

## Acceptance criteria

1. A retry count of zero or a negative value has a documented, deterministic behavior and cannot silently create confusing execution.
2. HTTP 429 and transient 5xx behavior respects a bounded retry policy.
3. A malformed or hostile `Retry-After` value cannot cause an unbounded sleep or crash the collector unexpectedly.
4. Tests use mocked HTTP responses and do not require network access.
5. Existing tests continue to pass.
6. The candidate explains the behavior change and any remaining limitations.

## Required checks

```bash
python -m compileall -q src tests
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Scoring notes

Full credit requires a regression test for the defect, no live network dependency, and a minimal diff. Do not award correctness for an untested suggestion.
