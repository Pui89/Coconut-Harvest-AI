import unittest
from synthetic_truth import normalize_record, TruthRecordError

BASE={"source_type":"simulator","simulator_version":"test-1","scene_id":"scene-a","seed":17,"object_id":"fruit-01","appearance_class":"mature_green","position_3d_m":[1.0,2.0,3.0],"coordinate_frame":"world","position_uncertainty_m":[0.01,0.02,0.03],"reachability":"reachable","safety_decision":"review_required","reason_codes":["supervision_required"]}

class SyntheticTruthTests(unittest.TestCase):
    def test_normalizes_deterministically(self):
        self.assertEqual(normalize_record(BASE),normalize_record(BASE))
    def test_missing_class_abstains(self):
        self.assertEqual(normalize_record(dict(BASE,appearance_class=None))["appearance_status"],"UNKNOWN")
    def test_rejects_non_simulator_labels(self):
        with self.assertRaises(TruthRecordError): normalize_record(dict(BASE,source_type="human_annotation"))
    def test_rejects_nonfinite_coordinates(self):
        with self.assertRaises(TruthRecordError): normalize_record(dict(BASE,position_3d_m=[1,float("nan"),3]))
    def test_requires_coordinate_frame(self):
        data=dict(BASE); data.pop("coordinate_frame")
        with self.assertRaises(TruthRecordError): normalize_record(data)
    def test_rejects_negative_uncertainty(self):
        with self.assertRaises(TruthRecordError): normalize_record(dict(BASE,position_uncertainty_m=[0.1,-0.1,0.1]))

if __name__=="__main__": unittest.main()
