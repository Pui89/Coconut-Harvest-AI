import csv
import tempfile
import unittest
from pathlib import Path

from tools.validate_coconut_review_manifest import validate_manifest


FIELDS = [
    "relative_path", "sha256", "label", "group_id", "split",
    "visual_review", "label_review", "commercial_training_rights",
    "derivative_rights", "attribution_recorded", "source_reference",
    "reviewer", "review_date",
]
GOOD_HASH = "a" * 64


class CoconutReviewManifestTests(unittest.TestCase):
    def write_manifest(self, rows):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "review.csv"
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def valid_row(self, **overrides):
        row = {
            "relative_path": "images/coconut_001.jpg",
            "sha256": GOOD_HASH,
            "label": "Young Green",
            "group_id": "orchardA-tree01-session01",
            "split": "train",
            "visual_review": "YES",
            "label_review": "YES",
            "commercial_training_rights": "YES",
            "derivative_rights": "YES",
            "attribution_recorded": "YES",
            "source_reference": "DOI:example",
            "reviewer": "reviewer-id",
            "review_date": "2026-12-10",
        }
        row.update(overrides)
        return row

    def test_empty_template_fails_closed(self):
        report = validate_manifest(self.write_manifest([]))
        self.assertFalse(report["candidate_ready_for_founder_approval"])
        self.assertFalse(report["training_approved"])

    def test_complete_record_only_becomes_founder_review_candidate(self):
        report = validate_manifest(self.write_manifest([self.valid_row()]))
        self.assertTrue(report["candidate_ready_for_founder_approval"])
        self.assertFalse(report["founder_approval_recorded"])
        self.assertFalse(report["training_approved"])
        self.assertFalse(report["training_ready"])

    def test_group_leakage_is_rejected(self):
        first = self.valid_row()
        second = self.valid_row(
            relative_path="images/coconut_002.jpg",
            sha256="b" * 64,
            split="test",
        )
        report = validate_manifest(self.write_manifest([first, second]))
        self.assertTrue(any(issue.startswith("group_leakage:")
                            for issue in report["issues"]))
        self.assertFalse(report["candidate_ready_for_founder_approval"])

    def test_duplicate_hash_is_rejected(self):
        first = self.valid_row()
        second = self.valid_row(relative_path="images/coconut_002.jpg")
        report = validate_manifest(self.write_manifest([first, second]))
        self.assertTrue(any(issue.startswith("duplicate_sha256:")
                            for issue in report["issues"]))


if __name__ == "__main__":
    unittest.main()
