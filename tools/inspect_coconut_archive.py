#!/usr/bin/env python3
"""Read-only inventory and SHA-256 audit for a manually acquired image ZIP.

The tool never extracts files, changes the archive, annotates images, or approves
training. It uses only Python's standard library.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import stat
import struct
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".bmp"}
MAX_ENTRIES = 100_000
MAX_UNCOMPRESSED_BYTES = 5 * 1024**3
CHUNK = 1024 * 1024


def image_dimensions(data: bytes) -> tuple[int | None, int | None]:
    """Read dimensions for PNG/JPEG/BMP without decoding or modifying pixels."""
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        return struct.unpack(">II", data[16:24])
    if data.startswith(b"BM") and len(data) >= 26:
        width, height = struct.unpack("<ii", data[18:26])
        return abs(width), abs(height)
    if data.startswith(b"\xff\xd8"):
        pos = 2
        while pos + 4 <= len(data):
            if data[pos] != 0xFF:
                pos += 1
                continue
            while pos < len(data) and data[pos] == 0xFF:
                pos += 1
            if pos >= len(data):
                break
            marker = data[pos]
            pos += 1
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                continue
            if pos + 2 > len(data):
                break
            segment_length = int.from_bytes(data[pos:pos + 2], "big")
            if segment_length < 2 or pos + segment_length > len(data):
                break
            if marker in {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                          0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}:
                if segment_length >= 7:
                    height, width = struct.unpack(">HH", data[pos + 3:pos + 7])
                    return width, height
                break
            pos += segment_length
    return None, None


def inspect_archive(archive_path: Path) -> dict:
    records, errors = [], []
    try:
        with zipfile.ZipFile(archive_path) as archive:
            infos = archive.infolist()
            if len(infos) > MAX_ENTRIES:
                raise ValueError(f"archive entry limit exceeded: {len(infos)} > {MAX_ENTRIES}")
            total_size = sum(item.file_size for item in infos)
            if total_size > MAX_UNCOMPRESSED_BYTES:
                raise ValueError(f"uncompressed size limit exceeded: {total_size}")
            seen_names = set()
            for info in infos:
                name = info.filename
                pure = PurePosixPath(name)
                mode = info.external_attr >> 16
                issues = []
                if (pure.is_absolute() or ".." in pure.parts or "\\" in name
                        or any(part == ".." for part in name.split("\\"))
                        or (pure.parts and ":" in pure.parts[0])):
                    issues.append("unsafe_archive_path")
                if stat.S_ISLNK(mode):
                    issues.append("symlink_entry")
                if name in seen_names:
                    issues.append("duplicate_archive_name")
                seen_names.add(name)
                if info.is_dir():
                    continue
                suffix = Path(name).suffix.lower()
                if suffix not in IMAGE_EXTENSIONS:
                    records.append({"archive_path": name, "file_size": info.file_size,
                                    "media_candidate": False, "issues": issues})
                    continue
                digest = hashlib.sha256()
                prefix = b""
                read_size = 0
                try:
                    with archive.open(info) as stream:
                        while True:
                            chunk = stream.read(CHUNK)
                            if not chunk:
                                break
                            if len(prefix) < 256 * 1024:
                                prefix += chunk[:256 * 1024 - len(prefix)]
                            digest.update(chunk)
                            read_size += len(chunk)
                    if read_size != info.file_size:
                        issues.append("uncompressed_size_mismatch")
                except (OSError, RuntimeError, zipfile.BadZipFile) as exc:
                    issues.append("read_error:" + str(exc))
                width, height = image_dimensions(prefix)
                if width is None or height is None:
                    issues.append("dimensions_not_decoded_by_standard_library")
                if read_size == 0:
                    issues.append("empty_image_file")
                records.append({
                    "archive_path": name, "file_size": info.file_size,
                    "media_candidate": True, "sha256": digest.hexdigest(),
                    "width": width, "height": height, "issues": issues,
                })
    except (OSError, zipfile.BadZipFile) as exc:
        raise ValueError(f"cannot read ZIP archive: {exc}") from exc

    image_records = [item for item in records if item.get("media_candidate")]
    hashes = Counter(item["sha256"] for item in image_records if item.get("sha256"))
    duplicates = sorted(value for value, count in hashes.items() if count > 1)
    for item in image_records:
        if item.get("sha256") in duplicates:
            item["issues"].append("duplicate_file_bytes_in_archive")
    for item in records:
        if item.get("issues"):
            errors.append(item["archive_path"] + ": " + ", ".join(item["issues"]))
    return {
        "schema": "pui89-coconut-archive-intake-audit-v1",
        "archive": archive_path.name,
        "archive_sha256": _sha256_file(archive_path),
        "archive_bytes": archive_path.stat().st_size,
        "entry_count": len(records),
        "image_candidate_count": len(image_records),
        "non_image_file_count": sum(not item.get("media_candidate") for item in records),
        "exact_duplicate_image_hash_count": len(duplicates),
        "image_candidates_with_issues": sum(bool(item["issues"]) for item in image_records),
        "errors": errors,
        "rights_review": "not_completed",
        "annotation_qa": "not_completed",
        "training_approved": False,
        "training_ready": False,
        "files": records,
        "limitations": [
            "Inventory and hashes do not establish licence, commercial-use, or training rights.",
            "Image dimensions are decoded only for PNG, JPEG, and BMP by this standard-library tool.",
            "No image pixels are visually reviewed and no labels are created or approved.",
            "Exact-byte hashes do not detect resized or visually similar duplicates.",
            "All images remain unapproved for training until independent rights and annotation gates pass."
        ],
    }


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Manually downloaded ZIP archive")
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args()
    try:
        report = inspect_archive(args.archive)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if not report["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
