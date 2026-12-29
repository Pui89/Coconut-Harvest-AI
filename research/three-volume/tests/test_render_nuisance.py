import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.coconut_3d_scene import render_scene
from tools.render_nuisance import apply_nuisance

class NuisanceRendererTests(unittest.TestCase):
    def scene(self):
        return render_scene({"scene_id":"nuisance-test","seed":7,"width":64,"height":48,
          "intrinsics":{"width":64,"height":48,"fx":55.0,"fy":55.0,"cx":31.5,"cy":23.5},
          "fruits":[{"object_id":"fruit-1","center_m":[0.0,0.0,3.0],
          "radii_m":[0.25,0.30,0.22],"appearance_class":"mature_green"}]})
    def test_lighting_changes_rgb_deterministically(self):
        base=self.scene()
        a=apply_nuisance(base,illumination_level=0.2,seed=9)
        b=apply_nuisance(base,illumination_level=0.2,seed=9)
        c=apply_nuisance(base,illumination_level=1.0,seed=9)
        self.assertEqual(a["rgb"],b["rgb"])
        self.assertNotEqual(a["rgb"],c["rgb"])
        self.assertEqual(a["ground_truth"]["objects"][0]["center_camera_xyz_m"],
                         base["ground_truth"]["objects"][0]["center_camera_xyz_m"])
    def test_occlusion_changes_depth_and_instance_visibility(self):
        base=self.scene()
        out=apply_nuisance(base,occlusion_fraction=0.25,seed=11)
        self.assertTrue(any(950 in row for row in out["instance_id"]))
        self.assertLess(out["ground_truth"]["objects"][0]["visible_mask_pixels"],
                        base["ground_truth"]["objects"][0]["visible_mask_pixels"])
    def test_invalid_nuisance_rejected(self):
        with self.assertRaises(ValueError):
            apply_nuisance(self.scene(),illumination_level=1.1)
    def test_zero_occlusion_preserves_geometry_buffers(self):
        base=self.scene()
        out=apply_nuisance(base,occlusion_fraction=0.0,texture_strength=0.0,seed=1)
        self.assertEqual(base["depth_m"],out["depth_m"])
        self.assertEqual(base["instance_id"],out["instance_id"])

if __name__ == "__main__":
    unittest.main()
