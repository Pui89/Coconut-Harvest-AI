import json, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.coconut_3d_scene import render_scene, render_jsonl

class Coconut3DSceneTests(unittest.TestCase):
    def config(self):
        return {"scene_id":"family-01-view-01","scene_family_id":"family-01","seed":19,"width":96,"height":72,
          "intrinsics":{"width":96,"height":72,"fx":90.0,"fy":90.0,"cx":47.5,"cy":35.5},
          "fruits":[
            {"object_id":"a","center_m":[-0.12,-0.05,3.0],"radii_m":[0.10,0.15,0.10],"appearance_class":"mature_green"},
            {"object_id":"b","center_m":[0.12,-0.05,3.2],"radii_m":[0.10,0.15,0.10],"appearance_class":"yellow"}]}
    def test_replay_is_deterministic(self):
        a,b=render_scene(self.config()),render_scene(self.config())
        self.assertEqual(a["rgb"],b["rgb"]); self.assertEqual(a["depth_m"],b["depth_m"])
        self.assertEqual(a["instance_id"],b["instance_id"]); self.assertEqual(a["ground_truth"],b["ground_truth"])
    def test_outputs_registered_instances_and_depth(self):
        r=render_scene(self.config()); ids={x for row in r["instance_id"] for x in row}
        self.assertIn(1,ids); self.assertIn(2,ids)
        self.assertTrue(any(z>0 for row in r["depth_m"] for z in row))
        self.assertEqual(r["ground_truth"]["coordinate_frame"],"camera_optical_x_right_y_down_z_forward_m")
    def test_appearance_hue_override_changes_material_not_geometry(self):
        a=self.config(); b=self.config()
        a["fruits"][0]["appearance_hue_center"]=0.25
        b["fruits"][0]["appearance_hue_center"]=0.65
        ra,rb=render_scene(a),render_scene(b)
        self.assertNotEqual(ra["rgb"],rb["rgb"])
        self.assertEqual(ra["ground_truth"]["objects"][0]["center_camera_xyz_m"],
                         rb["ground_truth"]["objects"][0]["center_camera_xyz_m"])
        bad=self.config(); bad["fruits"][0]["appearance_hue_center"]=1.5
        with self.assertRaises(ValueError): render_scene(bad)
    def test_label_independent_palette_breaks_class_hue_shortcut(self):
        a=self.config(); b=self.config()
        a["palette_mode"]="label_independent"; b["palette_mode"]="label_independent"
        a["fruits"]= [dict(a["fruits"][0], appearance_class="mature_green")]
        b["fruits"]= [dict(b["fruits"][0], appearance_class="yellow")]
        ra,rb=render_scene(a),render_scene(b)
        self.assertEqual(ra["ground_truth"]["objects"][0]["appearance_hue_center"],
                         rb["ground_truth"]["objects"][0]["appearance_hue_center"])
        self.assertEqual(ra["rgb"],rb["rgb"])
        self.assertEqual(ra["ground_truth"]["palette_mode"],"label_independent")

    def test_palette_mode_rejects_unknown_values(self):
        c=self.config(); c["palette_mode"]="secret_oracle"
        with self.assertRaises(ValueError): render_scene(c)

    def test_unknown_robot_reachability_is_fail_closed(self):
        self.assertEqual(render_scene(self.config())["ground_truth"]["robot_reachability"],"UNKNOWN_NO_DIMENSIONED_ROBOT_MODEL")
    def test_bad_dimensions_and_radii_rejected(self):
        c=self.config(); c["width"]=8
        with self.assertRaises(ValueError): render_scene(c)
        c=self.config(); c["fruits"][0]["radii_m"]=[0,0.1,0.1]
        with self.assertRaises(ValueError): render_scene(c)
        c=self.config(); c["fruits"][1]["object_id"]="a"
        with self.assertRaises(ValueError): render_scene(c)
    def test_jsonl_bundle_has_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); src=root/"scenes.jsonl"; out=root/"out"
            src.write_text(json.dumps(self.config())+"\n",encoding="utf-8")
            result=render_jsonl(src,out); manifest=json.loads((out/"render_manifest.json").read_text())
            self.assertEqual(result["scenes_rendered"],1)
            self.assertEqual(set(manifest[0]["files"]),{"rgb","depth","instance_mask","ground_truth"})
            for item in manifest[0]["files"].values():
                self.assertEqual(len(item["sha256"]),64); self.assertTrue((out/item["path"]).is_file())
            mask_path=out/manifest[0]["files"]["instance_mask"]["path"]
            header=mask_path.read_text().splitlines()[:3]
            values=[int(v) for line in mask_path.read_text().splitlines()[3:] for v in line.split()]
            self.assertGreaterEqual(int(header[2]),max(values))

if __name__=="__main__": unittest.main()
