# Coconut Harvest AI — Tree-Height Scope Decision

**Decision date:** 26 December 2026  
**Scope:** Coconut Harvest AI product, website, README files, engineering and data-collection documentation.  
**Decision status:** Proposed product target for engineering review; not a validated reach or harvest capability.

## Decision

Set the product's target coconut-palm height envelope to **0–20 metres inclusive**. Palms verified to exceed 20 m are outside the current product target and must be recorded as out-of-scope / survey-only unless a separately approved future revision changes the boundary.

This replaces the former 0–30 m product target. Existing images, records or research notes describing palms above 20 m may be retained as historical or out-of-scope material; they must not be silently counted as in-scope coverage.

## Important distinction

- **Tree height:** ground level to the top of the palm crown.
- **Target height envelope:** 0–20 m tree height; this is a product planning boundary.
- **Robot envelope:** preliminary stowed machine dimensions remain 2,600 × 1,475 × 1,800 mm (L × W × H), subject to engineering review.
- **Mechanical reach:** NOT YET VERIFIED. A 1.8 m-high compact ground vehicle does not thereby gain 20 m reach.
- **Harvesting capability:** NOT YET VERIFIED at every height. Detection or image coverage is not evidence of reach, cutting, capture or safe harvesting.

## Staged feasibility bands

| Palm height | Intended development focus | Release status |
|---|---|---|
| 0–3 m | Guarded ground-level test fixture and supervised perception | Candidate first test band; not validated harvesting |
| >3–6 m | Engineered extension / access subsystem feasibility | Concept and analysis only |
| >6–12 m | Purpose-built high-reach or climbing subsystem comparison | Not demonstrated |
| >12–20 m | Specialist tall-palm access, retention and recovery feasibility | Unvalidated; independent engineering and safety review required |
| >20 m | Outside current product target | Survey-only / no harvest claim |

These bands are planning categories, not guaranteed reach heights. A ground-based boom, climbing mechanism or alternative access method must be selected only after load cases, stability, braking/retention, wind, terrain, collision, recovery, operator exclusion zones and applicable safety requirements are independently reviewed.

## Fail-safe rule

Do not cut when target pose, measured height, reachability, stability, collision clearance, environmental limits, sensor health, capture readiness, communications, emergency stop or operator approval is missing, stale, contradictory or uncertain. Return SURVEY_ONLY, SAFE_HOLD or ABORT_NO_CUT.

## Required evidence before any height band is claimed

1. Defined mechanism geometry, extension limits and rated load path.
2. Structural, deflection, fatigue, centre-of-gravity, tip-risk and ground-bearing calculations.
3. Independent retention, braking, controlled lowering/capture and recovery design.
4. Sensor calibration and held-out 3D target-localisation evaluation by height band.
5. Simulation with documented assumptions and failure cases.
6. Guarded non-cutting tests, then staged instrumented physical tests under independent safety review.
7. Verified harvest outcomes, cycle time, failure/drop/damage/abort rates and incident/near-miss records.

Until evidence exists, mark each capability **NOT YET VERIFIED**. No autonomous or high-altitude cutting is authorised by this scope decision.

## Data and historical records

The in-scope image/data collection target is 0–20 m, stratified into four bands: H0 (0–<5 m), H1 (5–<10 m), H2 (10–<15 m), and H3 (15–20 m inclusive). Heights above 20 m remain out-of-scope. Unknown heights remain `height_unknown`; never infer exact height from perspective or image size.

This is a product-scope decision, not evidence that the dataset has 0–20 m coverage. Rights, provenance, privacy, measurement method, uncertainty, SHA-256, leakage-safe grouping and training approval remain separate gates.
