# Colour Selection Console — Vision Adapter Contract v1.0

**Status:** SPECIFIED; browser console prototype implemented. Live AI model and hardware integration are NOT IMPLEMENTED / NOT TESTED.

## Purpose
The console demonstrates operator-selected GREEN, YELLOW, BROWN and MIX modes. It accepts fruit-level detections from a future local perception adapter and applies deterministic selection rules. It does not train or execute a vision model.

## Prototype location
`prototypes/colour-selection-console/index.html`

Open the HTML file in a modern browser for a local UI demonstration. Select **Load demo detections** to inspect illustrative data. Demo records are synthetic and must never be treated as model output or harvest evidence.

## Adapter interface
A separately reviewed local integration may call:

```js
window.PUI89Console.setDetections({
  bunchId: "BUNCH-001",
  detections: [
    { id: "FRUIT-001", className: "yellow", confidence: 0.93, visible: true }
  ]
});
```

Allowed `className` values:
- `young_green`
- `mature_green`
- `yellow`
- `brown`

Each detection requires a stable fruit ID, class name, numeric confidence from 0 to 1, and visibility state. Invalid, unknown, occluded, or low-confidence detections must be rejected or abstained from by the production adapter. The current prototype excludes detections below 0.75 confidence; this is a demonstration threshold, not a validated operational threshold.

Read the current operator selection:

```js
window.PUI89Console.getSelection();
// { mode, classes, selectedIds }
```

The adapter must be local-first and must not upload orchard images. Record the exact model/version, input preprocessing, camera calibration where applicable, class mapping, confidence calibration, runtime, and failure states in the product evidence register before any operational use.

## Selection rules
- GREEN = `young_green` + `mature_green`
- YELLOW = `yellow`
- BROWN = `brown`
- MIX = exactly the classes checked by the operator in the MIX selector
- ALL = all four classes: `young_green`, `mature_green`, `yellow`, and `brown`

The five operator commands are GREEN, YELLOW, BROWN, MIX, and ALL. MIX is configurable; ALL is the fixed all-stage selection.

Changing the mode or MIX class set invalidates the previous scan; a fresh scan is required.

## Safety and actuation boundary
This prototype has **no camera capture integration, robot connection, cutter interface, PLC connection, safety controller, or actuator command**. The "Prepare dry-run cut plan" action only creates a browser-side demonstration record. The operator checkboxes are not safety-rated interlocks.

A production system must keep perception, selection planning, machine safety and actuator control as separate layers. Independent hardware safety controls must own emergency stop, guarding, safe torque/power removal, person/obstacle exclusion, arm workspace limits, bunch retention and fault recovery. Never wire the browser UI directly to a cutter.

## Mechanical compatibility
Fruit-level colour selection requires a mechanism capable of cutting the selected fruit/stalk individually. A single cut at the shared bunch attachment detaches the entire bunch; it cannot leave non-target-colour fruits attached. Whole-bunch cutting is therefore only compatible with a MIX/whole-bunch policy that accepts every fruit on that bunch.

## Acceptance checks for this software prototype
- Mode buttons update the selected mode.
- GREEN selects both green classes; YELLOW and BROWN select only their respective class.
- MIX selects only the checked class set.
- Low-confidence and occluded demo detections are excluded.
- Changing mode clears prior detections and requires a new scan.
- Dry-run plan is blocked when there are no selected detections.
- No actuator command is sent.

**Evidence statement:** UI behaviour is implemented in a static browser prototype. No real AI inference, camera integration, hardware safety, robotic cutting, or field validation is claimed.
