import math,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.robot_kinematics import forward_kinematics,inverse_kinematics_position,collision_check

def arm():
    return [{"a":1.0,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-math.pi,"q_max":math.pi,"type":"revolute","link_radius_m":0.04},
            {"a":1.0,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-math.pi,"q_max":math.pi,"type":"revolute","link_radius_m":0.04}]
class RobotKinematicsTests(unittest.TestCase):
    def test_forward_kinematics(self):
        p=forward_kinematics(arm(),[math.pi/2,0])["end_effector"]
        self.assertAlmostEqual(p[0],0,places=6); self.assertAlmostEqual(p[1],2,places=6)
    def test_inverse_kinematics_reaches_position(self):
        r=inverse_kinematics_position(arm(),[1,1,0],initial=[0.4,0.4],max_iterations=500)
        self.assertTrue(r["reachable"],r)
        self.assertLessEqual(r["position_error_m"],0.005)
    def test_sphere_collision(self):
        r=collision_check(arm(),[0,0],[{"center_m":[0.5,0,0],"radius_m":0.1}])
        self.assertFalse(r["collision_free"])

if __name__=="__main__": unittest.main()
