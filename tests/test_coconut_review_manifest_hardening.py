import json
import tempfile
import unittest
from pathlib import Path

from tools.build_coconut_review_manifest import build_manifest, safe_archive_path


class CoconutReviewManifestHardeningTests(unittest.TestCase):
    def test_rejects_non_string_and_windows_style_paths(self):
        self.assertFalse(safe_archive_path(None))
        self.assertFalse(safe_archive_path(42))
        self.assertFalse(safe_archive_path(r"images\\..\\outside.jpg"))
        self.assertFalse(safe_archive_path(r"C:\\outside.jpg"))
        self.assertTrue(safe_archive_path("images/coconut.jpg"))

    def test_rejects_non_object_audit_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audit = root / "audit.json"
            audit.write_text(json.dumps([]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "root must be an object"):
                build_manifest(audit, root / "review.csv")

    def test_malformed_issues_metadata_is_reported_not_crashed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            audit = root / "audit.json"
            audit.write_text(json.dumps({
                "schema": "pui89-coconut-archive-intake-audit-v1",
                "files": [{
                    "archive_path": "images/coconut.jpg",
                    "media_candidate": True,
                    "sha256": "b" * 64,
                    "issues": "not-a-list",
                }],
            }), encoding="utf-8")
            report = build_manifest(audit, root / "review.csv")
            self.assertEqual(report["image_rows_created"], 1)
            self.assertFalse(report["training_approved"])
            self.assertFalse(report["training_ready"])


if __name__ == "__main__":
    unittest.main()
