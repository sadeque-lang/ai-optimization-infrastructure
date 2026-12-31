# Computer Vision evaluation protocol

## Why this exists

The project roster includes Computer Vision, but no measured baseline is established. This protocol prevents model selection based on vendor claims or a single attractive demo. The first practical slice is real-time hand/gesture classification, with a fixed held-out test set and measured latency on the intended device.

## Implemented evaluator

- Code: `src/aiopt/cv_eval.py`
- Tests: `tests/test_cv_eval.py`
- Task contract: [gesture classification baseline](../../benchmarks/tasks/computer-vision-gesture-recognition.md)
- Harness guide: [evaluation/computer-vision/README.md](../../evaluation/computer-vision/README.md)

The standard-library evaluator validates dataset identity, split, classes and exact prediction coverage. It reports per-class/macro/micro precision, recall and F1, exact-match accuracy, p50/p95 latency, measured throughput and peak memory when supplied. It consumes metadata only and never loads images or executes a model.

## Before a real run

1. Select a public dataset with a license compatible with intended use.
2. Pin dataset version and checksums; split by subject/session to reduce leakage.
3. Pin model revision, preprocessing, runtime, hardware and precision.
4. Generate predictions on the held-out test set.
5. Repeat each configuration at least three times; record warm-up, batch size, concurrency, wall time and peak memory.
6. For interactive gesture control, additionally measure temporal flicker, false activations, dwell time and dropped frames. These are not yet computed by the initial evaluator.

## Scope limits

The initial implementation is image-level multi-label classification. Detection, segmentation, OCR, tracking and video temporal metrics need separate evaluators. No dataset/model baseline is claimed until a real, licensed dataset and actual target hardware run are reviewed. Synthetic CI fixtures validate the evaluator only.
