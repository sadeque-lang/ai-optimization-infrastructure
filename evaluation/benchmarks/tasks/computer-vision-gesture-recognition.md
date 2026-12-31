# Task: Real-time hand and gesture classification baseline

## Objective

Establish a reproducible, privacy-conscious baseline for real-time hand/gesture classification before selecting a model or optimizing runtime.

## Dataset gate

- Choose a public dataset with explicit research/commercial-use terms matching the intended deployment.
- Record dataset name, version, source URL, license, retrieval date, annotation format, class mapping and SHA-256 for every manifest/image shard.
- Split by person/session where possible; never let near-duplicate frames or the same subject leak across train/validation/test.
- Keep a fixed held-out test split. Do not put private camera recordings in the public repository.

## Model/run manifest

Record model ID and immutable revision, framework/runtime and versions, preprocessing, input dimensions, precision/quantization, hardware/driver, batch size, concurrency, warm-up policy, measured wall time and peak memory. Preserve the exact prediction file and its SHA-256.

## Acceptance criteria

1. The test dataset identity/version and split match between labels and predictions.
2. Every test image has exactly one prediction; no duplicate or unknown IDs/classes.
3. Report per-class, macro and micro precision/recall/F1 and exact-match accuracy.
4. Measure p50/p95 latency, throughput, peak memory and dropped-frame rate on target hardware.
5. Compare false positives/false negatives by gesture class and by lighting/occlusion/skin-tone/hand-size conditions where lawful, ethically collected and supported by the dataset.
6. Repeat each model/runtime configuration at least three times after warm-up; report mean and spread, not only best run.
7. Test temporal stability: flicker rate, minimum dwell time and false activation rate for gesture triggers.
8. Do not claim production readiness from synthetic fixtures or CPU-only CI tests.

## Initial scope boundary

The first harness supports image-level multi-label classification only. It does not calculate detection mAP, segmentation IoU, OCR error rates or tracking metrics. Add separate, task-appropriate evaluators rather than misusing classification F1.


## Dataset candidate decision

HaGRIDv2 is the preferred static-gesture candidate, pending exact license-PDF review and storage approval. The official repository reports 1,086,158 FullHD images, 33 gesture classes, 1.5 TB, and a 76/9/15 subject-ID split; a 512px variant is listed at 119.4 GB. Its license is described as a variant of CC BY-SA 4.0, with a specific license PDF that must be reviewed before download or commercial use. Jester offers 148,092 video clips at 12 FPS but is licensed for research purposes. EgoHands is a possible hand-localization dataset, not a gesture-label dataset.
