import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.generate_scene_records import generate
from tools.audit_dataset_splits import audit
from tools.synthetic_truth import normalize_record

class SharedSyntheticPipelineTests(unittest.TestCase):
    def test_generator_is_byte_deterministic(self):
        a = [json.dumps(x, sort_keys=True, separators=(",", ":")) for x in generate(200, 41)]
        b = [json.dumps(x, sort_keys=True, separators=(",", ":")) for x in generate(200, 41)]
        self.assertEqual(a, b)
        self.assertNotEqual(a, [json.dumps(x, sort_keys=True, separators=(",", ":")) for x in generate(200, 42)])

    def test_generator_passes_split_and_hash_audit(self):
        records = generate(5000, 20261228)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            path.write_text("".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in records), encoding="utf-8")
            result = audit(path)
        self.assertTrue(result["passed"], result["errors"][:10])
        self.assertEqual(result["records"], 5000)
        self.assertEqual(result["families"], 1000)
        self.assertEqual(set(result["split_counts"]), {"train", "validation", "test"})

    def test_synthetic_truth_accepts_generator_record(self):
        record = generate(1, 9)[0]
        normalized = normalize_record(record)
        self.assertEqual(normalized["source_type"], "simulator")
        self.assertEqual(normalized["scene_id"], record["scene_id"])
        self.assertEqual(len(normalized["record_sha256"]), 64)

    def test_synthetic_truth_rejects_non_simulator_labels(self):
        record = generate(1, 9)[0]
        record["source_type"] = "human_annotation"
        with self.assertRaises(ValueError):
            normalize_record(record)

if __name__ == "__main__":
    unittest.main()
