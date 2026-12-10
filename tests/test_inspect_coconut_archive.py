import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.inspect_coconut_archive import inspect_archive


class CoconutArchiveIntakeTests(unittest.TestCase):
    def test_reports_image_hash_dimensions_and_never_approves_training(self):
        # Minimal PNG header with dimensions 512 x 256; pixel decoding is not needed.
        png = (b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR"
               + (512).to_bytes(4, "big") + (256).to_bytes(4, "big")
               + b"\x08\x02\x00\x00\x00")
        with tempfile.TemporaryDirectory() as tmp:
            archive_path = Path(tmp) / "coconut.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("images/crown_001.png", png)
                archive.writestr("notes.txt", "source metadata")
            report = inspect_archive(archive_path)
        item = next(row for row in report["files"] if row["media_candidate"])
        self.assertEqual((item["width"], item["height"]), (512, 256))
        self.assertEqual(item["sha256"], hashlib.sha256(png).hexdigest())
        self.assertEqual(report["image_candidate_count"], 1)
        self.assertFalse(report["training_approved"])
        self.assertFalse(report["training_ready"])

    def test_flags_unsafe_archive_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive_path = Path(tmp) / "unsafe.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("../escape.jpg", b"not an image")
            report = inspect_archive(archive_path)
        self.assertTrue(any("unsafe_archive_path" in issue
                            for issue in report["files"][0]["issues"]))
        self.assertFalse(report["training_approved"])


if __name__ == "__main__":
    unittest.main()
