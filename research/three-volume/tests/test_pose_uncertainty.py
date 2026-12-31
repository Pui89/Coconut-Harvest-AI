import unittest
from tools.pose_uncertainty import propagate_pixel_depth_covariance

K={"fx":100.0,"fy":100.0,"cx":10.0,"cy":20.0}
V={k:0.0 for k in ("u","v","z","fx","fy","cx","cy")}

class PoseUncertaintyTests(unittest.TestCase):
    def test_zero_variance_has_zero_covariance(self):
        r=propagate_pixel_depth_covariance(10,20,2,K,V)
        self.assertEqual(r["position_m"],[0.0,0.0,2.0])
        self.assertEqual(r["covariance_m2"],[[0.0]*3 for _ in range(3)])

    def test_depth_variance_propagates_to_all_axes_off_axis(self):
        v=dict(V,z=0.04)
        r=propagate_pixel_depth_covariance(20,30,2,K,v)
        self.assertGreater(r["covariance_m2"][2][2],0)
        self.assertGreater(r["covariance_m2"][0][0],0)
        self.assertGreater(r["covariance_m2"][1][1],0)

    def test_pixel_variance_scales_with_depth(self):
        v=dict(V,u=1.0)
        near=propagate_pixel_depth_covariance(10,20,1,K,v)
        far=propagate_pixel_depth_covariance(10,20,3,K,v)
        self.assertAlmostEqual(far["covariance_m2"][0][0],9*near["covariance_m2"][0][0])

    def test_full_covariance_propagates_correlated_pixel_depth_error(self):
        cov = [[0.0] * 7 for _ in range(7)]
        cov[0][0] = 1.0
        cov[2][2] = 0.04
        cov[0][2] = cov[2][0] = 0.1
        r = propagate_pixel_depth_covariance(
            20, 20, 2, K, input_covariance=cov
        )
        self.assertEqual(r["input_covariance_model"], "full_correlated_input_covariance")
        # x=(u-cx)z/fx; the u-z cross term contributes to Var(x).
        independent = propagate_pixel_depth_covariance(
            20, 20, 2, K, dict(V, u=1.0, z=0.04)
        )
        self.assertGreater(r["covariance_m2"][0][0], independent["covariance_m2"][0][0])

    def test_full_covariance_matches_closed_form_correlated_x_variance(self):
        cov = [[0.0] * 7 for _ in range(7)]
        cov[0][0] = 0.25
        cov[2][2] = 0.0004
        cov[0][2] = cov[2][0] = 0.005
        result = propagate_pixel_depth_covariance(
            322.0, 241.0, 4.0, K, input_covariance=cov
        )
        # x=(u-cx)z/fx; dx/du=0.008 and dx/dz=0.004.
        expected = (0.008**2 * 0.25) + (0.004**2 * 0.0004) + (2 * 0.008 * 0.004 * 0.005)
        self.assertAlmostEqual(result["covariance_m2"][0][0], expected, places=12)

    def test_full_covariance_rejects_non_psd_matrix(self):
        cov = [[0.0] * 7 for _ in range(7)]
        cov[0][0] = cov[2][2] = 1.0
        cov[0][2] = cov[2][0] = 2.0
        with self.assertRaises(ValueError):
            propagate_pixel_depth_covariance(10, 20, 2, K, input_covariance=cov)

    def test_full_covariance_requires_symmetry(self):
        cov = [[0.0] * 7 for _ in range(7)]
        cov[0][0] = cov[2][2] = 1.0
        cov[0][2] = 0.2
        with self.assertRaises(ValueError):
            propagate_pixel_depth_covariance(10, 20, 2, K, input_covariance=cov)

    def test_rejects_invalid_variance_and_rotation(self):
        with self.assertRaises(ValueError):
            propagate_pixel_depth_covariance(1,2,3,K,dict(V,u=-1))
        bad=[[1,0,0],[0,2,0],[0,0,1]]
        with self.assertRaises(ValueError):
            propagate_pixel_depth_covariance(1,2,3,K,V,bad)

if __name__ == "__main__":
    unittest.main()
