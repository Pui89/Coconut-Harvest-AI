import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.validate_pose_uncertainty import run_monte_carlo

class PoseUncertaintyMonteCarloTests(unittest.TestCase):
    def test_seeded_replay(self):
        k={"fx":500.0,"fy":500.0,"cx":320.0,"cy":240.0}
        var={"u":0.25,"v":0.25,"z":0.0004,"fx":0.04,"fy":0.04,"cx":0.04,"cy":0.04}
        a=run_monte_carlo(322.0,241.0,4.0,k,var,samples=500,seed=8)
        b=run_monte_carlo(322.0,241.0,4.0,k,var,samples=500,seed=8)
        self.assertEqual(a,b)
        self.assertEqual(a["valid_samples"],500)
        self.assertEqual(len(a["empirical_covariance_m2"]),3)
    def test_correlated_covariance_monte_carlo_is_deterministic(self):
        k={"fx":500.0,"fy":500.0,"cx":320.0,"cy":240.0}
        cov=[[0.0]*7 for _ in range(7)]
        cov[0][0]=0.25; cov[2][2]=0.0004
        cov[0][2]=cov[2][0]=0.005
        a=run_monte_carlo(322.0,241.0,4.0,k,input_covariance=cov,samples=1000,seed=91)
        b=run_monte_carlo(322.0,241.0,4.0,k,input_covariance=cov,samples=1000,seed=91)
        self.assertEqual(a,b)
        self.assertEqual(a["input_covariance_model"],"full_correlated_input_covariance")
        self.assertEqual(a["valid_samples"],1000)
        self.assertEqual(a["joint_ellipsoid_coverage"]["status"], "undefined_singular_analytic_covariance")

    def test_correlated_monte_carlo_agrees_with_analytic_covariance(self):
        k={"fx":500.0,"fy":500.0,"cx":320.0,"cy":240.0}
        cov=[[0.0]*7 for _ in range(7)]
        cov[0][0]=0.25; cov[1][1]=0.25; cov[2][2]=0.0004
        cov[0][2]=cov[2][0]=0.005
        result=run_monte_carlo(
            322.0,241.0,4.0,k,input_covariance=cov,samples=20000,seed=1701
        )
        analytic=result["analytic_covariance_m2"][0][0]
        empirical=result["empirical_covariance_m2"][0][0]
        self.assertGreater(analytic,0)
        self.assertLess(abs(empirical/analytic-1.0),0.05)
        coverage=result["joint_ellipsoid_coverage"]
        self.assertEqual(coverage["status"],"computed")
        self.assertEqual(coverage["valid_samples"],20000)
        self.assertLess(abs(coverage["coverage"]["95_percent"]-0.95),0.02)


    def test_rejects_small_sample(self):
        with self.assertRaises(ValueError):
            run_monte_carlo(320,240,4,{"fx":500,"fy":500,"cx":320,"cy":240},
             {"u":0,"v":0,"z":0,"fx":0,"fy":0,"cx":0,"cy":0},samples=10)

if __name__=="__main__": unittest.main()
