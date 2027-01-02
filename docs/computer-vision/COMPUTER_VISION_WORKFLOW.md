# Computer Vision Workflow

Status: first-class project track for research, evaluation and deployment standards. Application code is maintained in its own repository; this repository does not own the It's Giving application files. No model training, GPU allocation or production vision service is enabled by this document.

## Scope

Computer Vision is a first-class track alongside LLM inference, RAG, orchestration, training, coding automation and evaluation.

Workstreams:
- Image classification and visual recognition.
- Object detection and instance/semantic segmentation.
- Pose and keypoint estimation; gesture recognition.
- Multi-object tracking, video analytics and optical flow.
- OCR and document/image understanding.
- Depth estimation, visual localization and vision-language models.
- Edge/mobile inference, camera pipelines and real-time streaming.

## Project ownership boundary

It's Giving is a standalone Computer Vision application/workstream, not a game-development subproject and not an application package in this repository. Its implementation and Windows/OBS release lifecycle belong in its dedicated repository. This repository provides the shared CV research catalog, dataset and license audits, evaluation harness, benchmark templates, model/runtime comparisons and deployment guidance. The dedicated repository URL is intentionally not guessed; add its canonical link when available.

Do not copy, merge or maintain application source here. Treat app-specific accuracy, webcam, OBS, tray, streaming and performance claims as unverified until the dedicated project records reproducible target-hardware evidence.

## Baseline stack

| Layer | Candidate tools | Selection rule |
|---|---|---|
| Core tensors/training | PyTorch, torchvision | Default research/training foundation; pin versions and record hardware. |
| Image/video I/O | OpenCV | Capture, decode, transform, camera and video pipelines; benchmark end-to-end, not just model time. |
| Model zoo / backbones | timm, Hugging Face Transformers | Compare supported weights, preprocessing, task fit and license. |
| Detection / segmentation | RF-DETR; evaluate other models per task | Compare COCO and domain-specific performance, throughput, memory and license. |
| Pose / hands | MediaPipe and task-specific PyTorch models | Validate against the target camera, lighting, pose and device; do not assume a benchmark transfers. |
| Tracking / visualization | supervision | Reproducible video processing, tracking utilities, annotation and metrics. |
| Dataset inspection | FiftyOne or equivalent local tooling | Detect leakage, duplicates, class imbalance and annotation errors before training. |
| Experiment tracking | CSV/JSON baseline first; MLflow when needed | Avoid adding a service until multiple experiments require it. |

Tool inclusion is a candidate roster, not a claim that every dependency is installed or integrated. Verify the exact model/repository license for the selected weights and deployment mode before commercial use. In particular, model families may contain variants with different terms.

## Evaluation contract

Every CV experiment must record:
- Dataset/version, license, split strategy, class map and annotation provenance.
- Model name, exact weight/checkpoint, code commit, library versions and preprocessing.
- Hardware, input resolution, batch size, precision/quantization and runtime backend.
- Quality: task-appropriate mAP/AP50:95, precision, recall, F1, per-class confusion, IoU/mIoU, keypoint AP, IDF1/HOTA/MOTA or OCR character/word error rate.
- Runtime: end-to-end latency (p50/p95), FPS, throughput, peak RAM/VRAM, startup/model-load time and dropped-frame rate.
- Robustness: lighting, blur, occlusion, camera angle, background, motion, domain shift and low-end hardware.
- Failure examples and a human-reviewed error taxonomy.

Do not collapse all CV tasks into one score. For detection, report mAP plus per-class precision/recall; for segmentation report mask AP or mIoU; for tracking report identity continuity and ID switches; for OCR report character/word error; for real-time camera use report p95 frame latency and dropped frames.

## Optimization order

1. Establish a reproducible baseline on a held-out, representative dataset.
2. Profile decode, resize, preprocessing, model, postprocessing and rendering separately.
3. Fix input resolution, batching and pipeline bottlenecks before changing architecture.
4. Evaluate quantization/ONNX/TensorRT/CoreML/OpenVINO only on supported target hardware and compare quality regression.
5. Use asynchronous capture/inference, bounded frame queues and stale-frame dropping for live streams where appropriate.
6. Promote only after quality, latency, memory and failure thresholds pass.

## Existing project connection

The separately maintained It's Giving Windows/OBS gesture-image application is a concrete CV workload. Its evaluation should measure gesture precision/recall per class, false activations per minute, missed gestures, calibration time, p50/p95 detection latency, FPS, CPU/GPU use, dropped frames and stability during OBS recording/streaming. The previously discussed 1–5% error target is a desired acceptance goal, not a verified result. Benchmark across lighting, distance, camera angle and backgrounds before claiming it.

## Initial open research sources

- PyTorch: https://pytorch.org/
- torchvision: https://github.com/pytorch/vision
- OpenCV: https://github.com/opencv/opencv
- timm: https://github.com/huggingface/pytorch-image-models
- Hugging Face Transformers: https://github.com/huggingface/transformers
- RF-DETR: https://github.com/roboflow/rf-detr
- supervision: https://github.com/roboflow/supervision
- FiftyOne: https://github.com/voxel51/fiftyone
- COCO benchmark: https://cocodataset.org/
- MediaPipe: https://github.com/google-ai-edge/mediapipe

## Guardrails

No dataset scraping that violates terms, no face/identity recognition by default, no collection of sensitive biometric data, and no training on private camera footage without explicit consent. Keep raw video local by default, minimize retention, and store pseudonymous aggregate metrics rather than identifiable frames.


## Edge profiling tools reviewed — 31 December 2026

[EdgeFirst Profiler](https://doc.edgefirst.ai/latest/profiler/) is a candidate for measuring the complete pipeline on target hardware. Its documentation describes capture, preprocessing, inference, postprocessing/NMS, accuracy scoring, per-stage timing and Perfetto traces; offline validation can write local metrics and predictions without publishing to its hosted Studio. The related [EdgeFirst HAL](https://github.com/EdgeFirstAI/hal) is Apache-2.0 and provides hardware abstraction/tensor/image-processing components.

This is a research candidate, not an adopted dependency. Before selecting it, confirm support for the target device, runtime and model format; inspect the profiler CLI distribution license separately (the GitHub API returned NOASSERTION for that repository); and compare its measurements with an independently instrumented baseline. For the first Workflow baseline, retain raw frames/labels, dataset split, model/preprocessing versions, accuracy metrics, end-to-end p50/p95, FPS, memory, power and dropped-frame measurements. A vendor demo is not a substitute for measurements on our own hardware.

Related resources: [The IoT Show edge profiling walkthrough](https://www.youtube.com/watch?v=NRIDIJes-4o), [Raspberry Pi + OpenVINO guide](https://www.raspberrypi.com/news/run-ultralytics-yolo-on-raspberry-pi-with-openvino/).


## Dataset and evaluation rights refresh — 2 January 2027

- Qualcomm Jester is a useful dynamic gesture candidate: 148,092 labelled clips across 27 classes. Qualcomm states it is available for research purposes under a dataset license agreement. Do not assume commercial redistribution or unrestricted use; review the agreement before acquisition or use. https://www.qualcomm.com/developer/software/jester-dataset
- The Roboflow EgoHands public derivative listing states CC BY 4.0 for that hosted derivative. This does not independently settle rights for all original source assets or other mirrors; pin the exact version and review the original paper/source terms. https://universe.roboflow.com/brad-dwyer/egohands-public
- HaGRID license and redistribution terms were not revalidated in this pass; it remains a candidate pending direct license confirmation.
- No dataset was downloaded or adopted during this audit. No real-world gesture accuracy, 1–5% error rate, FPS, p95 latency or memory baseline is claimed.

The first benchmark must pin dataset version and license, split identities, model weights, preprocessing, runtime/hardware, and report quality plus end-to-end p50/p95 latency, FPS, memory and failure cases. Keep the It's Giving application source and its Windows/OBS validation in its separate repository.
