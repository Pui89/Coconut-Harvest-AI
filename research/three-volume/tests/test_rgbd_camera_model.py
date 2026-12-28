import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.rgbd_camera_model import simulate_depth,unproject_pixel,camera_to_world

class RGBDCameraTests(unittest.TestCase):
    def test_projection_and_unprojection(self):
        k={"width":3,"height":3,"fx":100.0,"fy":100.0,"cx":1.0,"cy":1.0}
        r=simulate_depth([[0,0,2]],k)
        self.assertEqual(r["depth_m"][1][1],2.0)
        self.assertEqual(r["source_point_index"][1][1],0)
        self.assertEqual(unproject_pixel(1,1,2,k),[0.0,0.0,2.0])
    def test_z_buffer_keeps_nearest(self):
        k={"width":3,"height":3,"fx":100.0,"fy":100.0,"cx":1.0,"cy":1.0}
        r=simulate_depth([[0,0,3],[0,0,2]],k)
        self.assertEqual(r["depth_m"][1][1],2.0)
        self.assertEqual(r["source_point_index"][1][1],1)
    def test_invalid_depth_rejected(self):
        k={"width":3,"height":3,"fx":100.0,"fy":100.0,"cx":1.0,"cy":1.0}
        with self.assertRaises(ValueError): unproject_pixel(0,0,0,k)

if __name__=="__main__": unittest.main()
