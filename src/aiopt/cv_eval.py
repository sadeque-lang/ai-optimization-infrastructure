"""Deterministic, dependency-free evaluation for image-level CV classifiers.

This evaluator consumes local ground-truth and prediction metadata only. It
never downloads, opens, or uploads image files.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


def _require_text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value.strip()


def _labels(value: Any, classes: set[str], field: str) -> set[str]:
    if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
        raise ValueError(f"{field} must be a list of label strings")
    if len(value) != len(set(value)):
        raise ValueError(f"{field} contains duplicate labels")
    unknown = set(value) - classes
    if unknown:
        raise ValueError(f"{field} contains unknown labels: {sorted(unknown)}")
    return set(value)


def _records(payload: dict, field: str, classes: set[str], include_latency: bool) -> dict[str, dict]:
    rows = payload.get(field)
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{field} must be a non-empty list")
    result: dict[str, dict] = {}
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"{field}[{index}] must be an object")
        image_id = _require_text(row.get("image_id"), f"{field}[{index}].image_id")
        if image_id in result:
            raise ValueError(f"{field} contains duplicate image_id: {image_id}")
        labels = _labels(row.get("labels"), classes, f"{field}[{index}].labels")
        normalized = {"labels": labels}
        if include_latency:
            latency = row.get("latency_ms")
            if isinstance(latency, bool) or not isinstance(latency, (int, float)) or not math.isfinite(latency) or latency < 0:
                raise ValueError(f"{field}[{index}].latency_ms must be a finite non-negative number")
            normalized["latency_ms"] = float(latency)
        result[image_id] = normalized
    return result


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    position = (len(ordered) - 1) * percentile
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return round(ordered[lower], 4)
    fraction = position - lower
    return round(ordered[lower] + (ordered[upper] - ordered[lower]) * fraction, 4)


def _prf(tp: int, fp: int, fn: int) -> dict[str, float]:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": round(precision, 6), "recall": round(recall, 6), "f1": round(f1, 6)}


def evaluate(ground_truth: dict, predictions: dict) -> dict:
    """Validate matching dataset/model metadata and calculate multilabel metrics."""
    dataset_id = _require_text(ground_truth.get("dataset_id"), "ground_truth.dataset_id")
    dataset_version = _require_text(ground_truth.get("dataset_version"), "ground_truth.dataset_version")
    split = _require_text(ground_truth.get("split"), "ground_truth.split")
    if split != "test":
        raise ValueError("Evaluation must use the held-out 'test' split")
    classes_raw = ground_truth.get("classes")
    if not isinstance(classes_raw, list) or not classes_raw or any(not isinstance(x, str) or not x.strip() for x in classes_raw):
        raise ValueError("ground_truth.classes must be a non-empty list of strings")
    if len(classes_raw) != len(set(classes_raw)):
        raise ValueError("ground_truth.classes contains duplicates")
    classes = set(classes_raw)

    for key in ("dataset_id", "dataset_version", "split"):
        if predictions.get(key) != ground_truth.get(key):
            raise ValueError(f"predictions.{key} does not match ground truth")

    model = {
        key: _require_text(predictions.get(key), f"predictions.{key}")
        for key in ("model_id", "model_revision", "runtime", "hardware")
    }
    model["preprocessing"] = _require_text(predictions.get("preprocessing"), "predictions.preprocessing")

    truth = _records(ground_truth, "records", classes, include_latency=False)
    predicted = _records(predictions, "records", classes, include_latency=True)
    missing = sorted(set(truth) - set(predicted))
    extra = sorted(set(predicted) - set(truth))
    if missing or extra:
        raise ValueError(f"prediction coverage mismatch; missing={missing[:5]}, extra={extra[:5]}")

    per_class: dict[str, dict[str, float | int]] = {}
    totals = {"tp": 0, "fp": 0, "fn": 0}
    exact = 0
    for label in sorted(classes):
        tp = fp = fn = 0
        for image_id, expected in truth.items():
            actual = predicted[image_id]["labels"]
            if label in expected["labels"] and label in actual:
                tp += 1
            elif label not in expected["labels"] and label in actual:
                fp += 1
            elif label in expected["labels"] and label not in actual:
                fn += 1
        totals["tp"] += tp
        totals["fp"] += fp
        totals["fn"] += fn
        per_class[label] = {"support": sum(label in x["labels"] for x in truth.values()), **_prf(tp, fp, fn)}
    for image_id, expected in truth.items():
        if expected["labels"] == predicted[image_id]["labels"]:
            exact += 1

    macro = {
        metric: round(sum(values[metric] for values in per_class.values()) / len(per_class), 6)
        for metric in ("precision", "recall", "f1")
    }
    latencies = [row["latency_ms"] for row in predicted.values()]
    wall_time = predictions.get("wall_time_seconds")
    if wall_time is not None and (isinstance(wall_time, bool) or not isinstance(wall_time, (int, float)) or not math.isfinite(wall_time) or wall_time <= 0):
        raise ValueError("predictions.wall_time_seconds must be a finite positive number")
    throughput = None
    if wall_time:
        try:
            throughput = len(truth) / float(wall_time)
        except OverflowError as exc:
            raise ValueError("derived throughput must be a finite number") from exc
        if not math.isfinite(throughput):
            raise ValueError("derived throughput must be a finite number")
    peak_memory = predictions.get("peak_memory_mb")
    if peak_memory is not None and (isinstance(peak_memory, bool) or not isinstance(peak_memory, (int, float)) or not math.isfinite(peak_memory) or peak_memory < 0):
        raise ValueError("predictions.peak_memory_mb must be a finite non-negative number")

    return {
        "status": "evaluated",
        "dataset": {"id": dataset_id, "version": dataset_version, "split": split, "sample_count": len(truth)},
        "model": model,
        "metrics": {
            "micro": _prf(totals["tp"], totals["fp"], totals["fn"]),
            "macro": macro,
            "per_class": per_class,
            "exact_match_accuracy": round(exact / len(truth), 6),
            "latency_ms": {"p50": _percentile(latencies, 0.50), "p95": _percentile(latencies, 0.95)},
            "throughput_images_per_second": round(throughput, 6) if throughput is not None else None,
            "wall_time_seconds": round(float(wall_time), 6) if wall_time else None,
            "peak_memory_mb": round(float(peak_memory), 4) if peak_memory is not None else None,
        },
        "limitations": [
            "Image-level multi-label classification only; not object detection, segmentation, OCR or tracking.",
            "Latency and throughput are supplied measurements; this evaluator does not run the model.",
            "No dataset or model quality claim is made until a licensed, fixed test set and real predictions are supplied.",
        ],
    }


def render_markdown(result: dict) -> str:
    metrics = result["metrics"]
    lines = [
        "# Computer Vision evaluation report",
        "",
        f"- Status: {result['status']}",
        f"- Dataset: {result['dataset']['id']}@{result['dataset']['version']} ({result['dataset']['split']}, {result['dataset']['sample_count']} samples)",
        f"- Model: {result['model']['model_id']}@{result['model']['model_revision']}",
        f"- Runtime / hardware: {result['model']['runtime']} / {result['model']['hardware']}",
        "",
        "## Metrics",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Micro F1 | {metrics['micro']['f1']:.4f} |",
        f"| Macro F1 | {metrics['macro']['f1']:.4f} |",
        f"| Exact-match accuracy | {metrics['exact_match_accuracy']:.4f} |",
        f"| Latency p50 (ms) | {metrics['latency_ms']['p50']} |",
        f"| Latency p95 (ms) | {metrics['latency_ms']['p95']} |",
        f"| Throughput (images/s) | {metrics['throughput_images_per_second']} |",
        f"| Peak memory (MB) | {metrics['peak_memory_mb']} |",
        "",
        "## Per-class results",
        "",
        "| Class | Support | Precision | Recall | F1 |",
        "|---|---:|---:|---:|---:|",
    ]
    for label, values in metrics["per_class"].items():
        lines.append(f"| {label} | {values['support']} | {values['precision']:.4f} | {values['recall']:.4f} | {values['f1']:.4f} |")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in result["limitations"])
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ground-truth", required=True)
    parser.add_argument("--predictions", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--markdown", default=None)
    args = parser.parse_args(argv)
    truth = json.loads(Path(args.ground_truth).read_text(encoding="utf-8"))
    predictions = json.loads(Path(args.predictions).read_text(encoding="utf-8"))
    result = evaluate(truth, predictions)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.markdown:
        path = Path(args.markdown)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_markdown(result), encoding="utf-8")
    print(f"Evaluated {result['dataset']['sample_count']} samples; macro-F1={result['metrics']['macro']['f1']:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
