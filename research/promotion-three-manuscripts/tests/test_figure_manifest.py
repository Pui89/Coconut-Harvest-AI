"""Automated integrity checks for promotion manuscript visual assets."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
MANUSCRIPTS = ROOT / "research" / "promotion-three-manuscripts"
FIGURES = ROOT / "research" / "three-volume" / "figures"
EXPECTED = {
    "01_SYNTHETIC_IMAGE_COCONUT_APPEARANCE_CLASSIFICATION_EN.md": "promotion_paper1_appearance_visuals.svg",
    "01_SYNTHETIC_IMAGE_COCONUT_APPEARANCE_CLASSIFICATION_TH.md": "promotion_paper1_appearance_visuals.svg",
    "02_DETERMINISTIC_3D_COCONUT_GROUND_TRUTH_LOCALIZATION_REACHABILITY_EN.md": "promotion_paper2_3d_reachability_visuals.svg",
    "02_DETERMINISTIC_3D_COCONUT_GROUND_TRUTH_LOCALIZATION_REACHABILITY_TH.md": "promotion_paper2_3d_reachability_visuals.svg",
    "03_SAFETY_AWARE_COCONUT_HARVEST_PLANNING_FAULT_RECOVERY_EN.md": "promotion_paper3_safety_planning_visuals.svg",
    "03_SAFETY_AWARE_COCONUT_HARVEST_PLANNING_FAULT_RECOVERY_TH.md": "promotion_paper3_safety_planning_visuals.svg",
}

class FigureManifestTests(unittest.TestCase):
    def test_all_six_manuscripts_reference_the_correct_vector_figure(self):
        for name, figure in EXPECTED.items():
            with self.subTest(manuscript=name):
                text = (MANUSCRIPTS / name).read_text(encoding="utf-8")
                self.assertIn(figure, text)
                self.assertTrue("Supplementary Figure" in text or "ภาพประกอบเสริม" in text)
                self.assertTrue("synthetic" in text.lower() or "สังเคราะห์" in text)

    def test_all_vector_assets_exist_and_parse_as_svg(self):
        for name in set(EXPECTED.values()):
            with self.subTest(figure=name):
                path = FIGURES / name
                self.assertTrue(path.is_file(), f"Missing figure: {path}")
                root = ET.parse(path).getroot()
                self.assertTrue(root.tag.endswith("svg"))
                self.assertIn("viewBox", root.attrib)
                self.assertGreaterEqual(int(root.attrib["width"].replace("px", "")), 1200)
                self.assertGreaterEqual(int(root.attrib["height"].replace("px", "")), 800)
                self.assertIn("SYNTHETIC", "".join(root.itertext()))

    def test_supplementary_vector_references_resolve(self):
        for name in EXPECTED:
            with self.subTest(manuscript=name):
                text = (MANUSCRIPTS / name).read_text(encoding="utf-8")
                refs = re.findall(r"\]\((\.\./three-volume/figures/[^)]+\.svg)\)", text)
                self.assertTrue(refs, f"No supplementary SVG reference in {name}")
                for ref in refs:
                    self.assertTrue((MANUSCRIPTS / ref).resolve().is_file(), f"Broken reference: {ref}")

if __name__ == "__main__":
    unittest.main()
