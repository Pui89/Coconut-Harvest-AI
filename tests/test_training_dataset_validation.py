from __future__ import annotations

import csv
from pathlib import Path
from unittest.mock import patch

import pytest

from pui89_models.coconut_maturity import CLASSES, FEATURE_COUNT
from training.train_maturity_classifier import load_training_rows


FIELDS = [
    "filename", "class_label", "review_status", "group_id",
    "license_verified", "label_qa_status", "training_approved",
]


def make_reviewed_training_set(root: Path, *, training_approved: str = "yes") -> Path:
    rows = []
    for label in CLASSES:
        folder = root / "train" / label
        folder.mkdir(parents=True)
        (folder / "sample.jpg").write_bytes(b"synthetic fixture; feature extraction is mocked")
        rows.append({
            "filename": f"{label}/sample.jpg",
            "class_label": label,
            "review_status": "reviewed",
            "group_id": f"source-group-{label}",
            "license_verified": "yes",
            "label_qa_status": "passed",
            "training_approved": training_approved,
        })
    manifest = root / "review.csv"
    with manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return manifest


def test_current_four_class_manifest_loads_only_reviewed_training_images(tmp_path: Path) -> None:
    manifest = make_reviewed_training_set(tmp_path)
    with patch("training.train_maturity_classifier.extract_rgb_features", return_value=[0.0] * FEATURE_COUNT):
        rows, counts = load_training_rows(tmp_path, manifest)
    assert len(rows) == 4
    assert set(counts) == set(CLASSES)
    assert all(count == 1 for count in counts.values())


def test_training_loader_fails_closed_without_explicit_approval(tmp_path: Path) -> None:
    manifest = make_reviewed_training_set(tmp_path, training_approved="no")
    with patch("training.train_maturity_classifier.extract_rgb_features", return_value=[0.0] * FEATURE_COUNT):
        with pytest.raises(ValueError, match="approval gate failed"):
            load_training_rows(tmp_path, manifest)


def test_training_loader_rejects_class_folder_manifest_mismatch(tmp_path: Path) -> None:
    manifest = make_reviewed_training_set(tmp_path)
    rows = list(csv.DictReader(manifest.open("r", encoding="utf-8")))
    rows[0]["class_label"] = "yellow" if rows[0]["class_label"] != "yellow" else "brown_aging"
    with manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    with patch("training.train_maturity_classifier.extract_rgb_features", return_value=[0.0] * FEATURE_COUNT):
        with pytest.raises(ValueError, match="class folder/manifest mismatch"):
            load_training_rows(tmp_path, manifest)
