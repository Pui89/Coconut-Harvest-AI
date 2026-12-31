import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from depth_component_proposal_filter import filter_depth_components

class DepthComponentProposalFilterTests(unittest.TestCase):
    def test_round_compact_component_is_retained(self):
        r=filter_depth_components([{"pixel_count":50,"bbox_xyxy":[0,0,9,9]}])
        self.assertEqual(len(r["accepted"]),1)
        self.assertAlmostEqual(r["accepted"][0]["proposal_geometry"]["bbox_fill_ratio"],.5)
    def test_elongated_and_sparse_components_are_rejected(self):
        r=filter_depth_components([
            {"pixel_count":20,"bbox_xyxy":[0,0,2,19]},
            {"pixel_count":4,"bbox_xyxy":[0,0,9,9]}])
        self.assertEqual(len(r["accepted"]),0)
        self.assertIn("elongated_bbox",r["rejected"][0]["reasons"])
        self.assertIn("low_bbox_fill_ratio",r["rejected"][1]["reasons"])
    def test_invalid_bbox_rejected(self):
        with self.assertRaises(ValueError):
            filter_depth_components([{"pixel_count":4,"bbox_xyxy":[2,2,1,1]}])
    def test_configuration_validation(self):
        with self.assertRaises(ValueError):
            filter_depth_components([],max_aspect_ratio=.5)

if __name__=="__main__":
    unittest.main()
