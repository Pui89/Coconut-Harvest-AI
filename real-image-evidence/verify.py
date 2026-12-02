#!/usr/bin/env python3
"""Offline image-rights, SHA-256 integrity and repeatable local perception runner.

No network access, package installation, or model download is performed.
"""
from __future__ import annotations
import argparse, hashlib, json, shlex, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "real-image-evidence" / "manifest.json"
ALLOWED_LICENSES = {"CC0-1.0", "CC-BY-4.0", "CC-BY-2.0", "PUBLIC-DOMAIN"}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write-hashes", action="store_true", help="record hashes only after all rights checks pass")
    p.add_argument("--predict-command", help='local command template; use {image} and optionally {id}; no shell')
    p.add_argument("--output", default="real-image-evidence/runs/predictions.jsonl")
    args = p.parse_args()
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    images = data.get("images", [])
    if not images:
        print("BLOCKED: manifest has zero accepted real images; no perception result produced.")
        return 2
    errors = []
    for item in images:
        iid = item.get("id", "<missing-id>")
        for field in ("source_page_url", "source_file_url", "creator", "license_id", "license_url", "rights_evidence_path", "sha256"):
            if not item.get(field):
                errors.append(f"{iid}: missing {field}")
        if item.get("license_id") not in ALLOWED_LICENSES:
            errors.append(f"{iid}: license not on conservative allowlist")
        if item.get("commercial_use_verified") is not True:
            errors.append(f"{iid}: commercial_use_verified must be true after human review")
        if item.get("third_party_rights_review") != "clear":
            errors.append(f"{iid}: privacy/person/property/trademark review not marked clear")
        if item.get("attribution_required") and not item.get("attribution"):
            errors.append(f"{iid}: attribution required but absent")
        if item.get("sha256"):
            rel = Path(item.get("path", ""))
            path = (ROOT / rel).resolve()
            if ROOT.resolve() not in path.parents:
                errors.append(f"{iid}: path escapes repository")
            elif not path.is_file():
                errors.append(f"{iid}: image file missing: {rel}")
            elif sha256(path) != item["sha256"].lower():
                errors.append(f"{iid}: SHA-256 mismatch")
        elif not args.write_hashes:
            errors.append(f"{iid}: SHA-256 missing (run --write-hashes after rights review)")
    if errors:
        print("BLOCKED — fix evidence/integrity issues before perception:")
        print("\n".join(" - " + e for e in errors))
        return 2
    if args.write_hashes:
        for item in images:
            item["sha256"] = sha256((ROOT / item["path"]).resolve())
        MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Recorded SHA-256 for {len(images)} approved images in {MANIFEST.relative_to(ROOT)}")
        return 0
    print(f"PASS: {len(images)} image(s) rights-evidenced and SHA-256 verified.")
    if not args.predict_command:
        print("Integrity gate passed; AI inference not run (supply --predict-command with an already-installed local model).")
        return 0
    template = shlex.split(args.predict_command)
    out = (ROOT / args.output).resolve()
    if ROOT.resolve() not in out.parents:
        print("ERROR: output must remain inside repository"); return 2
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fp:
        for item in images:
            image = str((ROOT / item["path"]).resolve())
            cmd = [part.replace("{image}", image).replace("{id}", item["id"]) for part in template]
            if not any("{image}" in part for part in template):
                print("ERROR: predictor command must include {image}"); return 2
            result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False)
            record = {"image_id": item["id"], "sha256": item["sha256"], "command": cmd,
                      "returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
                      "run_utc": datetime.now(timezone.utc).isoformat()}
            fp.write(json.dumps(record, ensure_ascii=False) + "\n")
            if result.returncode:
                print(f"FAIL: predictor exited {result.returncode} for {item['id']}")
                return result.returncode
    print(f"Perception outputs written to {out.relative_to(ROOT)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
