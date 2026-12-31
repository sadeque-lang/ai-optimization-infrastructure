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


## Dataset candidates checked — 31 December 2026

| Dataset | Task fit | Size / split | License / restriction | Decision |
|---|---|---|---|---|
| [HaGRID / HaGRIDv2](https://github.com/hukenovs/hagrid) | Static gesture classification and gesture/hand detection; includes subject IDs and no-gesture samples | HaGRIDv2: 1,086,158 FullHD images, 33 gesture classes, 1.5 TB; official split is 76/9/15 by `user_id`. A 512px variant is listed at 119.4 GB. | Repository says a variant of CC BY-SA 4.0 and points to a specific [license PDF](https://github.com/hukenovs/hagrid/blob/master/license/en_us.pdf). Read the exact license before downloading, redistributing, training a commercial model or publishing derived artifacts. | **Preferred candidate** for static gesture baseline, subject to license review and storage approval. Use the official test split; do not create random frame-level splits. |
| [Jester (Qualcomm)](https://www.qualcomm.com/developer/software/jester-dataset) | Dynamic/video gesture recognition; 27 classes | 148,092 clips, 12 FPS, 22.8 GB; 8:1:1 train/dev/test. | Qualcomm states research-purpose use under a dataset license agreement. | Useful for temporal/dynamic research only unless broader rights are obtained; not the default for a commercial app. |
| [EgoHands derivative (Roboflow)](https://universe.roboflow.com/holeno/egohands-public) | Hand localization/segmentation, not gesture classification | 4,800 images from 48 egocentric video clips. | The listed derivative is CC BY 4.0; cite the original EgoHands paper and confirm derivative terms before use. | Possible separate hand-detector evaluation set; not a gesture-classification substitute. |

### Selection decision

Start with HaGRID as the static-gesture candidate because its classes and subject IDs align with the first classifier harness. Do not download the 119.4 GB or 1.5 TB collection yet. First inspect the exact license PDF, approve storage/compute, choose the intended gesture classes, and create a fixed subject-disjoint manifest referencing the official held-out test split. If the immediate use case requires dynamic gesture sequences, evaluate Jester only for research under its stated restriction or find a dataset with deployment-compatible rights.
