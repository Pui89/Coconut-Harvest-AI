import json
import tempfile
import unittest
from pathlib import Path
from render_procedural_scenes import render_jsonl
from audit_render_manifest import audit

class RenderManifestAuditTests(unittest.TestCase):
    def fixture(self,root):
        source=root/"records.jsonl"
        source.write_text(json.dumps({"scene_id":"scene-a","seed":3,"position_3d_m":[0,0,5],
            "camera_range_m":4.0,"appearance_code":"young_green"})+"\n",encoding="utf-8")
        out=root/"rendered"
        render_jsonl(source,out)
        return out/"render_manifest.json"

    def test_valid_render_bundle_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            report=audit(self.fixture(Path(tmp)))
            self.assertTrue(report["passed"],report["errors"])
            self.assertEqual(report["scenes"],1)

    def test_tampered_image_fails_hash_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest=self.fixture(Path(tmp))
            payload=json.loads(manifest.read_text(encoding="utf-8"))
            image_path=manifest.parent/payload[0]["files"]["rgb"]["path"]
            image_path.write_text(image_path.read_text(encoding="ascii")+"\n",encoding="ascii")
            report=audit(manifest)
            self.assertFalse(report["passed"])
            self.assertTrue(any("SHA-256 mismatch" in error for error in report["errors"]))

if __name__=="__main__":
    unittest.main()
