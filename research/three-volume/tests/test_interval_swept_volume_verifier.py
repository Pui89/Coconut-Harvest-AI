import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from interval_swept_volume_verifier import verify_interval_swept_volume
from run_interval_swept_volume_campaign import run
class IntervalSweptVolumeTests(unittest.TestCase):
 def test_mid_interval_crossing_detected(self):
  r=verify_interval_swept_volume([0,0],[0,0],[.5,-1,0],[.5,1,0],hazard_radius=.05)
  self.assertEqual(r["status"],"COLLISION")
 def test_clear_path_certified(self):
  r=verify_interval_swept_volume([0,0],[0,0],[.5,2,0],[.5,2.2,0],hazard_radius=.05)
  self.assertEqual(r["status"],"CERTIFIED_CLEAR")
 def test_unresolved_interval_fails_closed(self):
  r=verify_interval_swept_volume([0,0],[0,0],[.5,.06,0],[.5,.16,0],hazard_radius=.05,max_depth=0)
  self.assertEqual(r["status"],"UNCERTAIN_STOP"); self.assertTrue(r["stop_required"])
 def test_campaign_has_no_false_certified_clear(self):
  r=run(40,seed=20261231,dense_steps=250); self.assertEqual(r["false_certified_clear_count"],0)
if __name__=="__main__": unittest.main()
