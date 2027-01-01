import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.rgbd_camera_model import simulate_depth
from tools.depth_mask_localization import localize_depth_object

class DepthMaskLocalizationTests(unittest.TestCase):
    def fixture(self):
        k={"width":21,"height":21,"fx":100.0,"fy":100.0,"cx":10.0,"cy":10.0}
        points=[[0.1,0,2],[-0.1,0,2],[0,0.1,2],[0,-0.1,2],[0,0,1.9],[0,0,2.1]]
        return k,points
    def test_symmetric_target_center_localized_from_oracle_mask(self):
        k,points=self.fixture(); d=simulate_depth(points,k)
        r=localize_depth_object(d["depth_m"],d["source_point_index"],range(len(points)),k)
        self.assertEqual(r["status"],"estimated")
        for a,b in zip(r["estimate_xyz_m"],[0,0,2]): self.assertAlmostEqual(a,b,places=6)
    def test_invalid_depth_abstains(self):
        k,points=self.fixture(); d=simulate_depth(points,k,dropout_probability=0.999,seed=2)
        r=localize_depth_object(d["depth_m"],d["source_point_index"],range(len(points)),k,min_valid_points=3)
        self.assertEqual(r["status"],"abstain")
    def test_translation_is_inverted_to_world_frame(self):
        k={"width":21,"height":21,"fx":100.0,"fy":100.0,"cx":10.0,"cy":10.0}
        d=simulate_depth([[1,0,2],[1.1,0,2],[0.9,0,2],[1,0.1,2],[1,-0.1,2]],k,translation_world_to_camera=(-1,0,0))
        r=localize_depth_object(d["depth_m"],d["source_point_index"],range(5),k,translation_world_to_camera=(-1,0,0))
        self.assertEqual(r["status"],"estimated")
        self.assertAlmostEqual(r["estimate_xyz_m"][0],1.0,places=6)
    def test_non_orthonormal_rotation_rejected(self):
        k,points=self.fixture()
        with self.assertRaises(ValueError): simulate_depth(points,k,rotation_world_to_camera=((2,0,0),(0,1,0),(0,0,1)))

if __name__=="__main__": unittest.main()
