# Coconut Harvest AI — One-Unit Field Capacity & Customer Sizing

**Date:** 26 December 2026  
**Status:** PROPOSED ENGINEERING / CUSTOMER-PLANNING TARGET — NOT FIELD-VALIDATED  
**Applies to:** one Coconut Harvest AI mobile harvesting unit

## 1. Customer-facing capacity definition

Do not sell the robot using tree height alone. Specify capacity as a measured combination of:
- palms visited and safely serviced per operating shift;
- eligible bunches successfully harvested per shift;
- net orchard area represented by those palms;
- labour-hours, machine-hours and operating cost per harvested bunch and tonne;
- availability, relocation time, downtime, damage and safety outcomes.

A palm counts as **serviced** only when the robot reaches its planned work position, assesses the relevant crown/bunch, completes the approved task or records a safe skip, and logs the outcome. Merely driving past a palm does not count as harvested.

## 2. Orchard density reference

For planning calculations, use a conventional square-layout reference:
- 7.5 × 7.5 m: approximately 177 palms/ha;
- 8 × 8 m: approximately 156 palms/ha.

Actual density varies with cultivar, planting pattern, terrain, intercropping, missing palms and local agronomic practice. Measure the customer's actual layout before quoting capacity.

Source references:
- Coconut Board, Government of India, *Coconut* cultivation guidance: 7.5 × 7.5 m to 8 × 8 m, approximately 177 to 156 palms/ha.
- ICAR–CPCRI, coconut cultivation practices: 7.5 × 7.5 m square layout, approximately 175 palms/ha.

## 3. Proposed one-unit shift target

Use an 8-hour planned shift as the initial customer-planning basis. The following are **engineering targets to test**, not achieved performance:

| Scenario | Palms serviced per 8-hour shift | Equivalent orchard area at 156–177 palms/ha |
|---|---:|---:|
| Conservative pilot target | 40 | 0.23–0.26 ha (2,260–2,560 m²) |
| Initial design target | 50 | 0.28–0.32 ha (2,825–3,205 m²) |
| Stretch target | 60 | 0.34–0.38 ha (3,390–3,845 m²) |

**Recommended provisional specification:** design and test toward 50 palms per 8-hour shift, with a minimum pilot acceptance threshold of 40 palms per shift under a defined representative orchard and crop condition. The 60-palm figure is a stretch target only. No public performance claim is allowed until repeatable field trials verify it.

The area is the equivalent area represented by the number of palms serviced at the reference planting density. It is not a promise that every bunch in that area is harvest-ready, reachable, safely cut or collected. Report actual bunches, kilograms, successful cuts and skipped trees separately.

## 4. Calculation method

`equivalent_area_ha = palms_serviced / measured_palms_per_ha`

`area_m2 = equivalent_area_ha × 10,000`

`required_units = ceil((farm_area_ha × measured_palms_per_ha) / (palms_per_unit_shift × available_shifts))`

For a customer farm, use the measured density and the actual number of workable shifts in the harvest window. Include rain, soil condition, slope, blocked access, transport, charging/refuelling, cleaning, maintenance, operator breaks and non-harvestable/unsafe trees in the available-shift and field-efficiency assumptions. Do not assume 8 hours of continuous cutting.

## 5. Illustrative customer sizing

At the initial design target of 50 palms per shift:
- 5 ha at 156–177 palms/ha contains about 780–885 palms and requires approximately 16–18 unit-shifts for one full pass.
- 10 ha contains about 1,560–1,770 palms and requires approximately 32–36 unit-shifts for one full pass.

These are arithmetic planning examples, not guaranteed harvest-cycle completion times. If a customer has a shorter harvest window, calculate additional units from the formula above or offer a managed harvesting-service model rather than overselling one machine.

## 6. Operating envelope and multi-tree efficiency

The intended concept is **one setup position → service several reachable adjacent palms/bunches → secure and lower each bunch under control → reposition only when required**. This is a design hypothesis. The number of palms reachable from one setup is not yet known.

Measure and record:
- setup-to-first-bunch time;
- palms and eligible bunches served per setup;
- successful bunches per hour and per shift;
- boom repositioning and vehicle relocation time;
- travel distance, turning time and blocked-row events;
- bunch mass, support/retention load and lowering time;
- failed reach, safe skip, abort and recovery rates;
- labour-hours, fuel/energy, maintenance, downtime and damage;
- ground bearing, slope, wet-soil traction and clearance.

The preliminary vehicle envelope is 2,600 × 1,475 × 1,800 mm and the 0–20 m value is a palm-height product planning boundary. Neither establishes boom reach, horizontal working radius, number of trees per setup, field capacity or safe harvesting. Those values require a defined boom geometry, stability/load calculations and instrumented field tests.

## 7. Customer fit — provisional, not a market-validated segmentation

- **Small farms:** consider shared ownership, cooperative use or a contracted harvesting service if utilisation is too low to justify a dedicated unit.
- **Medium farms:** one unit may fit only if measured farm area, tree count and harvest window satisfy the unit-capacity calculation.
- **Large farms / contractors:** size a fleet from measured palms, shift availability, service coverage and peak harvest window; do not assume one robot covers an entire large estate.

A purchase recommendation must compare total cost of ownership with the customer's current harvesting method: labour-hours, contractor cost, bunches and kg harvested, losses/damage, travel, downtime, maintenance, financing (if any), service support and resale/lifetime assumptions. PUI89 does not promise payback until customer-specific data supports it.

## 8. Field validation gate

Before publishing or quoting rated capacity:
1. Define the machine and boom geometry, horizontal reach, vertical working envelope and safe operating exclusions.
2. Select representative orchards with measured spacing, terrain, soil, slope, palm heights and crown/bunch geometry.
3. Establish a manual/contractor baseline on comparable trees and crop conditions.
4. Run repeated instrumented shifts; publish sample size, shift duration, weather, operator count and downtime.
5. Report median and range for palms/shift, eligible and harvested bunches/shift, kg/shift, area-equivalent/shift, labour-hours, cost, skips, failures, damage and safety events.
6. Validate bunch retention, controlled lowering, emergency stop, stability, wind limits and recovery independently before any live cutting at a height band.
7. Set customer-specific guaranteed capacity only after repeatable field evidence and service capacity exist.

**Current evidence status:** no verified palms/shift, bunches/shift, kg/shift, hectares/shift, number of palms per setup, payback or field productivity exists. All numerical capacities in this document are proposed planning/test targets only.
