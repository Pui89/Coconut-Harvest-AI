import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR = ROOT / "research" / "three-volume" / "tools" / "generate_synthetic_benchmark_assets.py"


class SyntheticBenchmarkAssetTests(unittest.TestCase):
    def generate(self, destination):
        subprocess.run(
            [sys.executable, str(GENERATOR), "--out", str(destination),
             "--seed", "20270101", "--per-paper", "2"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        )

    def test_deterministic_replay_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            self.generate(a)
            self.generate(b)
            files_a = sorted(p.relative_to(a).as_posix() for p in a.rglob("*") if p.is_file())
            files_b = sorted(p.relative_to(b).as_posix() for p in b.rglob("*") if p.is_file())
            self.assertEqual(files_a, files_b)
            for rel in files_a:
                self.assertEqual((a / rel).read_bytes(), (b / rel).read_bytes(), rel)
            manifest = json.loads((a / "SHA256SUMS.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["record_count"], 6)
            self.assertTrue(manifest["synthetic_only"])
            for entry in manifest["files"]:
                raw = (a / entry["path"]).read_bytes()
                self.assertEqual(len(raw), entry["bytes"])
                self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"])

    def test_paper_specific_ground_truth_and_no_overclaim(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "assets"
            self.generate(out)
            records = [json.loads(line) for line in
                       (out / "ground_truth.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual({r["paper_id"] for r in records},
                             {"PUI89-PSP-C01", "PUI89-PSP-C02", "PUI89-PSP-C03"})
            self.assertTrue(all(r["synthetic_only"] for r in records))
            c01 = [r for r in records if r["paper_id"].endswith("C01")]
            self.assertTrue(all(r["palette_independent_of_label"] for r in c01))
            c02 = [r for r in records if r["paper_id"].endswith("C02")]
            self.assertTrue(all(len(r["depth_map_m"]) == r["height"] for r in c02))
            c03 = [r for r in records if r["paper_id"].endswith("C03")]
            self.assertTrue(all(r["illustrative_route_only"] and not r["planner_verified"] for r in c03))


if __name__ == "__main__":
    unittest.main()
