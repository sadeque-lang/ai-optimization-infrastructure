import unittest

from aiopt.cv_eval import evaluate, render_markdown


def sample():
    truth = {
        "dataset_id": "gesture-smoke",
        "dataset_version": "0.1.0",
        "split": "test",
        "classes": ["open_palm", "fist"],
        "records": [
            {"image_id": "frame-001", "labels": ["open_palm"]},
            {"image_id": "frame-002", "labels": ["fist"]},
            {"image_id": "frame-003", "labels": ["open_palm"]},
        ],
    }
    predictions = {
        "dataset_id": "gesture-smoke",
        "dataset_version": "0.1.0",
        "split": "test",
        "model_id": "demo-gesture-model",
        "model_revision": "test-rev-1",
        "runtime": "cpu-test",
        "hardware": "CI runner",
        "preprocessing": "fixture-only",
        "wall_time_seconds": 0.3,
        "peak_memory_mb": 128,
        "records": [
            {"image_id": "frame-001", "labels": ["open_palm"], "latency_ms": 10},
            {"image_id": "frame-002", "labels": ["open_palm"], "latency_ms": 20},
            {"image_id": "frame-003", "labels": ["open_palm"], "latency_ms": 30},
        ],
    }
    return truth, predictions


class ComputerVisionEvaluationTests(unittest.TestCase):
    def test_metrics_are_deterministic_and_reported(self):
        truth, predictions = sample()
        result = evaluate(truth, predictions)
        self.assertEqual(result["dataset"]["sample_count"], 3)
        self.assertEqual(result["metrics"]["per_class"]["open_palm"]["f1"], 0.8)
        self.assertEqual(result["metrics"]["per_class"]["fist"]["recall"], 0.0)
        self.assertAlmostEqual(result["metrics"]["exact_match_accuracy"], 2 / 3, places=6)
        self.assertEqual(result["metrics"]["latency_ms"]["p50"], 20.0)
        self.assertEqual(result["metrics"]["throughput_images_per_second"], 10.0)
        self.assertIn("Limitations", render_markdown(result))

    def test_held_out_test_split_is_required(self):
        truth, predictions = sample()
        truth["split"] = "train"
        predictions["split"] = "train"
        with self.assertRaisesRegex(ValueError, "held-out 'test'"):
            evaluate(truth, predictions)

    def test_dataset_identity_must_match(self):
        truth, predictions = sample()
        predictions["dataset_version"] = "different"
        with self.assertRaisesRegex(ValueError, "dataset_version"):
            evaluate(truth, predictions)

    def test_missing_or_extra_predictions_fail_closed(self):
        truth, predictions = sample()
        predictions["records"].pop()
        with self.assertRaisesRegex(ValueError, "coverage mismatch"):
            evaluate(truth, predictions)
        truth, predictions = sample()
        predictions["records"].append({"image_id": "unknown", "labels": [], "latency_ms": 1})
        with self.assertRaisesRegex(ValueError, "coverage mismatch"):
            evaluate(truth, predictions)

    def test_unknown_labels_and_duplicate_ids_are_rejected(self):
        truth, predictions = sample()
        predictions["records"][0]["labels"] = ["not-a-class"]
        with self.assertRaisesRegex(ValueError, "unknown labels"):
            evaluate(truth, predictions)
        truth, predictions = sample()
        predictions["records"].append(dict(predictions["records"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate image_id"):
            evaluate(truth, predictions)

    def test_derived_throughput_overflow_is_rejected(self):
        truth, predictions = sample()
        predictions["wall_time_seconds"] = 1e-320
        with self.assertRaisesRegex(ValueError, "derived throughput must be a finite number"):
            evaluate(truth, predictions)

    def test_invalid_runtime_measurements_are_rejected(self):
        truth, predictions = sample()
        predictions["records"][0]["latency_ms"] = -1
        with self.assertRaisesRegex(ValueError, "latency_ms"):
            evaluate(truth, predictions)
        truth, predictions = sample()
        predictions["wall_time_seconds"] = 0
        with self.assertRaisesRegex(ValueError, "wall_time_seconds"):
            evaluate(truth, predictions)


if __name__ == "__main__":
    unittest.main()
