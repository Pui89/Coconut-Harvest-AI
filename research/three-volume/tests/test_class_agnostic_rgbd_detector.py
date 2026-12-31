import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from class_agnostic_rgbd_detector import detect_fruit_candidates
from run_v1_3d_benchmark import run, _score_non_oracle_detection


class ClassAgnosticRGBDDetectorTests(unittest.TestCase):
    def test_detects_synthetic_component_without_mask_input(self):
        rgb = [[(100, 130, 80) for _ in range(12)] for _ in range(10)]
        depth = [[5.0 for _ in range(12)] for _ in range(10)]
        for y in range(3, 7):
            for x in range(4, 8):
                rgb[y][x] = (180, 150, 60)
                depth[y][x] = 3.5
        result = detect_fruit_candidates(rgb, depth, min_depth_m=2.5, max_depth_m=4.7)
        self.assertEqual(result["status"], "proposals")
        self.assertEqual(result["candidate_count"], 1)
        self.assertEqual(result["candidates"][0]["bbox_xyxy"], [4, 3, 7, 6])
        self.assertEqual(result["inference_inputs"], ["rgb", "depth_m"])
        self.assertEqual(result["forbidden_inputs_used"], [])

    def test_rejects_invalid_rgbd_dimensions_and_values(self):
        with self.assertRaises(ValueError):
            detect_fruit_candidates([[(1, 2, 3)]], [])
        with self.assertRaises(ValueError):
            detect_fruit_candidates([[(1, 2, 3)]], [[float("nan")]])
        with self.assertRaises(ValueError):
            detect_fruit_candidates([[(1, 2)]], [[1.0]])

    def test_detection_metrics_penalize_false_proposals(self):
        metrics = _score_non_oracle_detection([
            {"truth_boxes": [[0, 0, 4, 4]], "candidate_boxes": [[0, 0, 4, 4], [8, 8, 9, 9]]},
            {"truth_boxes": [[1, 1, 3, 3]], "candidate_boxes": []},
        ])
        self.assertEqual((metrics["true_positive"], metrics["false_positive"], metrics["false_negative"]), (1, 1, 1))
        self.assertEqual(metrics["precision"], 0.5)
        self.assertEqual(metrics["recall"], 0.5)

    def test_exact_iou_matching_preserves_maximum_cardinality(self):
        # Greedy highest-IoU matching chooses candidate 0 -> truth 0 (0.75),
        # leaving candidate 1 unmatched. Exact assignment chooses 0 -> truth 1
        # (0.50) and 1 -> truth 0 (0.60), recovering both valid objects.
        metrics = _score_non_oracle_detection([{
            "truth_boxes": [[2, 3, 5, 6], [2, 3, 3, 5]],
            "candidate_boxes": [[2, 3, 4, 6], [1, 3, 4, 6]],
        }], iou_threshold=0.50)
        self.assertEqual(metrics["true_positive"], 2)
        self.assertEqual(metrics["false_positive"], 0)
        self.assertEqual(metrics["false_negative"], 0)
        self.assertAlmostEqual(metrics["mean_matched_iou"], 0.55)

    def test_validation_threshold_is_selected_without_using_test_labels(self):
        rows = [
            {"scene_id": "val-a", "split": "validation", "truth_boxes": [[0, 0, 4, 4]],
             "candidates": [{"bbox_xyxy": [0, 0, 4, 4], "score": 0.9},
                            {"bbox_xyxy": [8, 8, 9, 9], "score": 0.1}]},
            {"scene_id": "test-a", "split": "test", "truth_boxes": [[0, 0, 4, 4]],
             "candidates": [{"bbox_xyxy": [0, 0, 4, 4], "score": 0.9},
                            {"bbox_xyxy": [8, 8, 9, 9], "score": 0.1}]},
        ]
        metrics = _score_non_oracle_detection(rows)
        self.assertEqual(metrics["selected_score_threshold"], 0.9)
        self.assertEqual(metrics["precision"], 1.0)
        self.assertEqual(metrics["recall"], 1.0)
        self.assertEqual(metrics["threshold_selection"], "validation-family F1; locked test families used once")

    def test_detector_only_mode_skips_oracle_classifier(self):
        result = run(30, seed=9104, width=40, height=32, detector_only=True,
                     detector_bootstrap_replicates=50)
        self.assertTrue(result["detector_only"])
        self.assertEqual(result["ablations"], {})
        self.assertIn("precision", result["non_oracle_detection"])
        self.assertEqual(result["non_oracle_detection"]["family_cluster_bootstrap_95"]["replicates"], 50)

    def test_integrated_benchmark_reports_non_oracle_detection_separately(self):
        result = run(30, seed=9103, width=40, height=32, palette_mode="label_independent")
        detection = result["non_oracle_detection"]
        self.assertEqual(result["detector"], "class_agnostic_rgbd_connected_components_v1")
        self.assertIn("precision", detection)
        self.assertIn("recall", detection)
        self.assertIn("mean_matched_iou", detection)
        self.assertIn("exact maximum-cardinality one-to-one assignment", detection["matching"])
        self.assertIn("oracle-ROI upper bound for the appearance classifier only", result["roi_policy"])


if __name__ == "__main__":
    unittest.main()
