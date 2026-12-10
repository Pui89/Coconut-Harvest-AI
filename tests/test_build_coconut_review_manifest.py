import csv
import json
import tempfile
import unittest
from pathlib import Path

from tools.build_coconut_review_manifest import build_manifest, FIELDS


class CoconutReviewManifestBuilderTests(unittest.TestCase):
    def make_audit(self, root, files):
        path = root / "audit.json"
        path.write_text(json.dumps({
            "schema": "pui89-coconut-archive-intake-audit-v1",
            "files": files,
            "training_approved": False,
            "training_ready": False,
        }), encoding="utf-8")
        return path

    def test_builds_rows_but_leaves_all_review_and_training_gates_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audit = self.make_audit(root, [{
                "archive_path": "images/coconut_001.jpg",
                "media_candidate": True,
                "sha256": "a" * 64,
                "file_size": 1234,
                "width": 512,
                "height": 512,
                "issues": [],
            }])
            output = root / "review.csv"
            report = build_manifest(audit, output)
            with output.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["sha256"], "a" * 64)
            self.assertEqual(rows[0]["label"], "")
            self.assertEqual(rows[0]["group_id"], "")
            self.assertEqual(rows[0]["split"], "")
            self.assertEqual(rows[0]["commercial_training_rights"], "")
            self.assertFalse(report["training_approved"])
            self.assertFalse(report["training_ready"])
            self.assertEqual(len(FIELDS), len(rows[0]))

    def test_skips_unsafe_paths_and_invalid_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audit = self.make_audit(root, [
                {"archive_path": "../escape.jpg", "media_candidate": True, "sha256": "a" * 64},
                {"archive_path": "images/nohash.jpg", "media_candidate": True, "sha256": "bad"},
            ])
            report = build_manifest(audit, root / "review.csv")
            self.assertEqual(report["image_rows_created"], 0)
            self.assertEqual(report["records_skipped"], 2)

    def test_rejects_unknown_audit_schema(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audit = root / "audit.json"
            audit.write_text(json.dumps({"schema": "unknown", "files": []}), encoding="utf-8")
            with self.assertRaises(ValueError):
                build_manifest(audit, root / "review.csv")


if __name__ == "__main__":
    unittest.main()
