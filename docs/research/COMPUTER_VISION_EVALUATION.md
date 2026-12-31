# Computer Vision evaluation protocol

## Why this exists

The project roster includes Computer Vision, but no measured baseline is established. This protocol prevents model selection based on vendor claims or a single attractive demo. The first practical slice is real-time hand/gesture classification, with a fixed held-out test set and measured latency on the intended device.

## Implemented evaluator

- Code: `src/aiopt/cv_eval.py`
- Tests: `tests/test_cv_eval.py`
- Task contract: [gesture classification baseline](../../evaluation/benchmarks/tasks/computer-vision-gesture-recognition.md)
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


## Dataset candidates checked — 31 December 2026

| Dataset | Task fit | Size / split | License / restriction | Decision |
|---|---|---|---|---|
| [HaGRID / HaGRIDv2](https://github.com/hukenovs/hagrid) | Static gesture classification and gesture/hand detection; includes subject IDs and no-gesture samples | HaGRIDv2: 1,086,158 FullHD images, 33 gesture classes, 1.5 TB; official split is 76/9/15 by `user_id`. A 512px variant is listed at 119.4 GB. | Repository says a variant of CC BY-SA 4.0 and points to a specific [license PDF](https://github.com/hukenovs/hagrid/blob/master/license/en_us.pdf). Read the exact license before downloading, redistributing, training a commercial model or publishing derived artifacts. | **Preferred candidate** for static gesture baseline, subject to license review and storage approval. Use the official test split; do not create random frame-level splits. |
| [Jester (Qualcomm)](https://www.qualcomm.com/developer/software/jester-dataset) | Dynamic/video gesture recognition; 27 classes | 148,092 clips, 12 FPS, 22.8 GB; 8:1:1 train/dev/test. | Qualcomm states research-purpose use under a dataset license agreement. | Useful for temporal/dynamic research only unless broader rights are obtained; not the default for a commercial app. |
| [EgoHands derivative (Roboflow)](https://universe.roboflow.com/holeno/egohands-public) | Hand localization/segmentation, not gesture classification | 4,800 images from 48 egocentric video clips. | The listed derivative is CC BY 4.0; cite the original EgoHands paper and confirm derivative terms before use. | Possible separate hand-detector evaluation set; not a gesture-classification substitute. |

### Selection decision

Start with HaGRID as the static-gesture candidate because its classes and subject IDs align with the first classifier harness. Do not download the 119.4 GB or 1.5 TB collection yet. First inspect the exact license PDF, approve storage/compute, choose the intended gesture classes, and create a fixed subject-disjoint manifest referencing the official held-out test split. If the immediate use case requires dynamic gesture sequences, evaluate Jester only for research under its stated restriction or find a dataset with deployment-compatible rights.
