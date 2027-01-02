"""Automated integrity checks for the promotion manuscript visual assets."""
from pathlib import Path
import re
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

def test_all_six_manuscripts_reference_the_correct_vector_figure():
    for name, figure in EXPECTED.items():
        text = (MANUSCRIPTS / name).read_text(encoding="utf-8")
        assert figure in text, f"{name} does not reference {figure}"
        assert "Supplementary Figure" in text or "ภาพประกอบเสริม" in text
        assert "synthetic" in text.lower() or "สังเคราะห์" in text

def test_all_vector_assets_exist_and_parse_as_svg():
    expected = set(EXPECTED.values())
    for name in expected:
        path = FIGURES / name
        assert path.is_file(), f"Missing figure: {path}"
        root = ET.parse(path).getroot()
        assert root.tag.endswith("svg"), f"Not SVG: {path}"
        assert root.attrib.get("viewBox"), f"Missing viewBox: {path}"
        assert int(root.attrib["width"].replace("px", "")) >= 1200
        assert int(root.attrib["height"].replace("px", "")) >= 800

def test_figure_references_are_not_broken_for_supplementary_visuals():
    for name in EXPECTED:
        text = (MANUSCRIPTS / name).read_text(encoding="utf-8")
        refs = re.findall(r"\]\((\.\./three-volume/figures/[^)]+\.svg)\)", text)
        for ref in refs:
            path = (MANUSCRIPTS / ref).resolve()
            assert path.is_file(), f"Broken figure reference in {name}: {ref}"
