import math, unittest
from pui89_engineering_calcs import boom_root_moment_nm, cantilever_tip_deflection_m, bending_stress_pa, hydraulic_force_n, static_stability_factor
class TestCoconutCalculators(unittest.TestCase):
    def test_boom_moment(self): self.assertGreater(boom_root_moment_nm(5,20,100,5),0)
    def test_deflection(self): self.assertGreater(cantilever_tip_deflection_m(1000,2,200e9,1e-5),0)
    def test_stress(self): self.assertAlmostEqual(bending_stress_pa(1000,1e-5),1e8)
    def test_hydraulic_force(self): self.assertAlmostEqual(hydraulic_force_n(10e6,0.001),10000)
    def test_stability(self): self.assertAlmostEqual(static_stability_factor(20000,10000),2)
if __name__ == "__main__": unittest.main()
