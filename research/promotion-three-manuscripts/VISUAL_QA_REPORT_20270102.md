# Visual QA Report — 2027-01-02

## Scope
Three academic vector illustrations were created for the three promotion manuscripts and embedded in both Thai and English versions (six manuscript files total).

## Checks implemented
- SVG assets include explicit width/height, viewBox, title and description.
- Assets carry a visible SYNTHETIC / SIMULATED / CONCEPTUAL disclaimer.
- Six manuscript references are added, one per language version.
- Automated tests validate expected references, SVG parsing, minimum canvas dimensions, and relative paths.

## Not claimed
- No field photographs were created or implied.
- No new experiment, measurement, annotation dataset, 3D scan, robot geometry, or safety validation was generated.
- SVG XML checks are not equivalent to human visual inspection at print size.

## Outstanding
1. Export each SVG to journal-ready PNG at 300 DPI (or higher) using a verified renderer.
2. Inspect all figures at single-column and full-page print size, including Thai glyph rendering where applicable.
3. Confirm each target journal's accepted formats, color profile, font embedding, and figure width requirements.
4. Re-run repository tests and CI after the commit.

## Status
**PARTIAL / HOLD.** Vector illustration creation and six-manuscript integration are prepared. The complete acceptance gate is not passed because 300-DPI PNGs and final human visual QA remain outstanding.
