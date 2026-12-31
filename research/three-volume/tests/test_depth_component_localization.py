import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.depth_component_localization import localize_depth_components

class DepthComponentLocalizationTests(unittest.TestCase):
    def setUp(self):
        self.k={"width":9,"height":7,"fx":100.0,"fy":100.0,"cx":4.0,"cy":3.0}

    def test_single_component_estimates_without_instance_mask(self):
        d=[[0.0]*9 for _ in range(7)]
        for y in (2,3,4):
            for x in (3,4,5): d[y][x]=2.0 + (0.001 if x==5 else 0.0)
        r=localize_depth_components(d,self.k,min_component_pixels=3)
        self.assertEqual(r["status"],"estimated")
        self.assertEqual(r["reason"],"single_depth_component")
        self.assertAlmostEqual(r["estimate_camera_xyz_m"][0],0.0,places=6)
        self.assertAlmostEqual(r["estimate_camera_xyz_m"][1],0.0,places=6)
        self.assertAlmostEqual(r["estimate_camera_xyz_m"][2],2.0,places=6)

    def test_multiple_components_abstain_without_prior(self):
        d=[[0.0]*9 for _ in range(7)]
        for y in (1,2):
            for x in (1,2,3): d[y][x]=1.5
        for y in (4,5):
            for x in (5,6,7): d[y][x]=2.5
        r=localize_depth_components(d,self.k,min_component_pixels=3)
        self.assertEqual(r["status"],"abstain")
        self.assertEqual(r["reason"],"ambiguous_multiple_depth_components")
        self.assertEqual(r["candidate_count"],2)

    def test_depth_prior_selects_one_component(self):
        d=[[0.0]*9 for _ in range(7)]
        for y in (1,2):
            for x in (1,2,3): d[y][x]=1.5
        for y in (4,5):
            for x in (5,6,7): d[y][x]=2.5
        r=localize_depth_components(d,self.k,min_component_pixels=3,expected_depth_range_m=[2.0,3.0])
        self.assertEqual(r["status"],"estimated")
        self.assertAlmostEqual(r["estimate_camera_xyz_m"][2],2.5)

    def test_single_pixel_noise_is_filtered(self):
        d=[[0.0]*9 for _ in range(7)]
        d[3][4]=1.0
        r=localize_depth_components(d,self.k,min_component_pixels=3)
        self.assertEqual(r["reason"],"no_qualifying_depth_component")

    def test_empty_frame_still_validates_camera_intrinsics(self):
        with self.assertRaises(ValueError):
            localize_depth_components([[0.0]], {"width":1,"height":1,"fx":0.0,"fy":1.0,"cx":0.0,"cy":0.0})

    def test_invalid_values_and_settings_rejected(self):
        d=[[0.0]*9 for _ in range(7)]
        d[2][2]=float("inf")
        with self.assertRaises(ValueError): localize_depth_components(d,self.k)
        with self.assertRaises(ValueError): localize_depth_components([[0.0]],self.k,depth_jump_abs_m=-1)

if __name__=="__main__": unittest.main()
