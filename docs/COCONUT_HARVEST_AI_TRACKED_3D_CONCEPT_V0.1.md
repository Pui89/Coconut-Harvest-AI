# Coconut Harvest AI — Tracked 3D Concept Reference

**Document ID:** PUI89-CHAI-3D-CRAWLER-001  
**Revision:** 0.1  
**Status:** PROPOSED / VISUAL REFERENCE ONLY  
**Product:** Coconut Harvest AI (CHV-000001)

## Purpose

Provide a consistent interactive visual reference for the proposed ground-based coconut harvesting platform. The viewer shows twin rubber crawler tracks rather than ordinary wheels, a low chassis, low-mounted powertrain, deployable outriggers, a high-reach articulated boom, a guarded concept end-effector, a sensor mast and an optional collection cradle.

**Viewer:** https://pui89.github.io/coconut-3d.html

## Architecture represented

- Two independently driven rubber crawler assemblies with replaceable agricultural tread.
- Longitudinal crawler contact patches, visible rollers and end sprockets.
- Low-mounted battery/powertrain mass concept.
- Raised/rounded front track approach profile.
- Four deployable stabiliser/outrigger supports.
- Centre-mounted slew base and articulated telescopic boom.
- Camera/sensor mast and guarded bunch-handling end-effector concept.
- Optional removable collection cradle.

## Preliminary reference envelope

- Stowed vehicle envelope: 2,400–2,800 L × 1,350–1,600 W × 1,650–1,950 H mm.
- Crawler contact width study: 250–350 mm per track.
- Ground-clearance study: 350–500 mm, subject to centre-of-gravity and stability trade-off.
- First boom sizing study: 8–12 m; longer reach remains a separate research target.

These are study values, not dimensions extracted from the 3D model and not released manufacturing specifications.

## Mandatory engineering boundaries

1. The platform is ground-based; tree climbing is excluded.
2. Crawler width, contact length, tension, tread, ground pressure, traction, braking and turning performance require calculation and instrumented testing.
3. The complete centre-of-gravity envelope must be assessed for boom stow, slew, extension and payload states.
4. Outrigger reactions, pad bearing pressure and ditch-edge setbacks require structural and soil-bearing analysis.
5. Crawler length alone does not establish ditch-crossing capability.
6. Amphibious operation remains HOLD. No flotation, water propulsion, waterproof rating or intentional water operation is represented.
7. AI is advisory only. It must not authorize cutting or hazardous machine movement.
8. No prototype, reach, payload, stability, traction, safety or field performance is validated by this visual.

## Evidence status

**PROPOSED CONCEPT / NOT YET VERIFIED.** This viewer is for portfolio communication and early design review. It is not CAD, a bill of materials, a manufacturing package, a safety assessment or physical test evidence.

## Related controlled documents

- [Rubber Crawler, Stability & Ditch-Crossing Engineering Specification](COCONUT_RUBBER_CRAWLER_STABILITY_SPEC_V0.1.md)
- [Product Definition and Evidence Boundaries](COCONUT_HARVEST_AI_PRODUCT_DEFINITION_V1.0.md)
- [Global Manufacturing Design Brief](PUI89_GLOBAL_MANUFACTURING_DESIGN_BRIEF_V1.0.md)


## Coordinated engineering package v0.2

See [Tracked Chassis Engineering Package](COCONUT_TRACKED_CHASSIS_ENGINEERING_PACKAGE_V0.2.md) and the editable [OpenSCAD concept source](../cad/concept/coconut_harvest_ai_tracked_chassis_concept_v0_1.scad). The package covers running gear, independent drive/tensioning, chassis/powertrain packaging, outrigger load distribution, boom/stability envelope and BOM/factory transfer. All calculations and component selections remain open; the source is not suitable for fabrication.
