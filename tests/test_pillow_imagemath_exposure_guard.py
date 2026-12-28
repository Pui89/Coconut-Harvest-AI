"""Guard against introducing the affected Pillow ImageMath execution path."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOTS = (ROOT / "src", ROOT / "apps", ROOT / "tools")
FORBIDDEN = (
    re.compile(r"\bfrom\s+PIL\s+import\s+ImageMath\b"),
    re.compile(r"\bimport\s+PIL\.ImageMath\b"),
    re.compile(r"\bImageMath\s*\.\s*(?:eval|lambda_eval)\b"),
)


class PillowImageMathExposureGuardTests(unittest.TestCase):
    def test_product_code_does_not_import_or_execute_imagemath(self):
        violations = []
        for source_root in SOURCE_ROOTS:
            if not source_root.exists():
                continue
            for path in source_root.rglob("*.py"):
                text = path.read_text(encoding="utf-8")
                for pattern in FORBIDDEN:
                    if pattern.search(text):
                        violations.append(f"{path.relative_to(ROOT)}: {pattern.pattern}")
        self.assertEqual(violations, [], "\n".join(violations))


if __name__ == "__main__":
    unittest.main()
