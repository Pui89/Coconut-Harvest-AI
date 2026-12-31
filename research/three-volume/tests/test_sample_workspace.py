import sys,unittest,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.sample_workspace import sample_workspace

class WorkspaceSamplingTests(unittest.TestCase):
    def model(self):
        return [
          {"a":0.0,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-math.pi/2,"q_max":math.pi/2,"type":"revolute","link_radius_m":0.01},
          {"a":0.5,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-math.pi/2,"q_max":math.pi/2,"type":"revolute","link_radius_m":0.01}]
    def test_deterministic_voxelized_workspace(self):
        a=sample_workspace(self.model(),samples_per_joint=5,voxel_size_m=0.1)
        b=sample_workspace(self.model(),samples_per_joint=5,voxel_size_m=0.1)
        self.assertEqual(a,b)
        self.assertEqual(a["sampled_configurations"],25)
        self.assertGreater(a["occupied_voxels"],0)
        self.assertLessEqual(a["collision_free_voxels"],a["occupied_voxels"])
    def test_obstacle_reduces_collision_free_configurations(self):
        m=self.model()
        baseline=sample_workspace(m,samples_per_joint=5)
        blocked=sample_workspace(m,samples_per_joint=5,sphere_obstacles=[{"center_m":[0.5,0.0,0.0],"radius_m":0.12}])
        self.assertLess(blocked["collision_free_configurations"],baseline["collision_free_configurations"])
    def test_configuration_budget_rejected(self):
        with self.assertRaises(ValueError): sample_workspace(self.model(),samples_per_joint=100,max_configurations=1000)
    def test_invalid_voxel_and_joint_sampling_rejected(self):
        with self.assertRaises(ValueError): sample_workspace(self.model(),voxel_size_m=0)
        with self.assertRaises(ValueError): sample_workspace(self.model(),samples_per_joint=1)

if __name__=="__main__": unittest.main()
