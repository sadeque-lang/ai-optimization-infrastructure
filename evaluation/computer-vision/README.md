# Computer Vision evaluation harness

This is the first reproducible CV evaluation slice: image-level multi-label classification. It is intentionally dependency-free and consumes metadata/predictions produced by an external model runner. It does not load images or execute a model.

## Run

```bash
PYTHONPATH=src python -m aiopt.cv_eval \
  --ground-truth path/to/ground_truth.json \
  --predictions path/to/predictions.json \
  --output reports/cv-evaluation.json \
  --markdown reports/cv-evaluation.md
```

## Input contract

Ground truth requires `dataset_id`, `dataset_version`, `split: "test"`, a unique `classes` list, and unique records of `image_id` plus ground-truth `labels`.

Predictions must repeat the exact dataset ID/version/split and provide `model_id`, `model_revision`, `runtime`, `hardware`, `preprocessing`, optional measured `wall_time_seconds` and `peak_memory_mb`, plus one prediction per ground-truth image. Each prediction record contains `image_id`, `labels`, and measured `latency_ms`.

## Reported metrics

- Per-class, macro and micro precision/recall/F1.
- Exact-match accuracy for multi-label predictions.
- p50/p95 per-image latency.
- Throughput from measured wall-clock duration; left null when unavailable.
- Peak memory from runner-supplied measurements; left null when unavailable.

## Integrity rules

- Only a held-out `test` split is accepted.
- Dataset identity/version must match exactly.
- Missing/extra predictions, duplicate IDs, unknown labels, invalid latency and invalid runtime measurements fail closed.
- The evaluator does not verify dataset licensing, annotation quality, subject leakage, model provenance or hardware measurements. Record those in the benchmark run manifest and independently review them.
- Synthetic unit-test fixtures are not a benchmark result.

## Current status

No real dataset or model has been evaluated. The first planned target is real-time hand/gesture classification, reflecting the project's interactive perception use case. Choose a licensed dataset and target hardware before publishing a baseline. Detection, segmentation, OCR and tracking need task-specific evaluators and are explicitly out of scope here.
