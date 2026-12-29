# Coconut Harvest AI — Non-China BOM evidence rules v1.0

The current 25-line BOM remains HOLD/TBD. This document defines what evidence is required before any line can be selected or quoted as an approved component.

## Mandatory fields per line
1. Manufacturer legal name and official website.
2. Exact manufacturer part number and revision.
3. Manufacturing country for the exact item and production site where available.
4. Country of origin evidence appropriate to the item (manufacturer declaration, certificate of origin, customs/manufacturing record or auditable supplier documentation).
5. Full datasheet and revision, plus applicable material/quality certificates.
6. Verified quantity, unit price, currency, quotation date, MOQ, lead time and quote validity.
7. Lifecycle status, change-notice policy, warranty and repair/replacement path.
8. Criticality, failure mode, environmental rating and incoming inspection.
9. Approved alternate with independent origin evidence.
10. Supply-chain ownership/control and subcontracted process disclosure.

## Prohibited and HOLD conditions
- China-origin hardware, components, materials, subassemblies, manufacturing inputs or critical outsourced production processes are prohibited.
- China-controlled ownership, beneficial control, joint ventures or strategic dependency are prohibited.
- Unknown country of manufacture, unclear origin, unverifiable part number, grey-market supply, missing datasheet or unexplained substitution is HOLD.
- Supplier country, distributor address, brand nationality or shipping origin is not proof of manufacturing origin.
- A supplier's generic statement that a product is “non-China” is not enough for safety-critical parts without item-specific traceability.

## Engineering selection
Do not select motors, brakes, structural alloys, actuators, bearings, fasteners, cables, cameras, depth sensors, controllers or safety devices until loads, duty cycles, environmental envelope, interfaces and safety integrity requirements are frozen. The BOM is an evidence register, not a shopping list. Never replace unknown price/origin with zero or assumptions.

## Approval flow
Candidate -> datasheet and technical review -> manufacturing COO evidence -> supplier/ownership review -> cost and lifecycle verification -> engineering approval -> controlled BOM release. Any change to manufacturer, exact MPN, manufacturing site or subcontractor reopens the origin and engineering review.
