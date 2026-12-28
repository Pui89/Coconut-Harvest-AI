import json
import tempfile
import unittest
from pathlib import Path
from render_procedural_scenes import render_jsonl

class ProceduralRendererTests(unittest.TestCase):
    def test_emits_rgb_depth_mask_and_hash_manifest(self):
        record = {
            "scene_id":"scene-test-0001", "seed":7, "position_3d_m":[0,0,5],
            "camera_range_m":4.5, "appearance_code":"yellow"
        }
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            src=root/"records.jsonl"
            src.write_text(json.dumps(record)+"\n", encoding="utf-8")
            out=root/"rendered"
            result=render_jsonl(src,out)
            self.assertEqual(result["scenes_rendered"],1)
            manifest=json.loads((out/"render_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(set(manifest[0]["files"]),{"rgb","depth","instance_mask"})
            for item in manifest[0]["files"].values():
                path=out/item["path"]
                self.assertTrue(path.is_file())
                self.assertEqual(len(item["sha256"]),64)
            self.assertTrue((out/"scene-test-0001.ppm").read_text().startswith("P3"))
            self.assertTrue((out/"scene-test-0001.depth.pgm").read_text().startswith("P2"))
            self.assertTrue((out/"scene-test-0001.mask.pgm").read_text().startswith("P2"))

    def test_render_is_byte_deterministic(self):
        record={"scene_id":"scene-test-0002","seed":11,"position_3d_m":[1,2,6],
                "camera_range_m":8.0,"appearance_code":"mature_green"}
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); src=root/"r.jsonl"
            src.write_text(json.dumps(record)+"\n",encoding="utf-8")
            a,b=root/"a",root/"b"
            render_jsonl(src,a); render_jsonl(src,b)
            for suffix in (".ppm",".depth.pgm",".mask.pgm"):
                self.assertEqual((a/("scene-test-0002"+suffix)).read_bytes(),
                                 (b/("scene-test-0002"+suffix)).read_bytes())

if __name__ == "__main__":
    unittest.main()
