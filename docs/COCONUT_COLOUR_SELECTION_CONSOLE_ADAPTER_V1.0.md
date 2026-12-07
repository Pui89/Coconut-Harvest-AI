# Colour Selection Console — Vision Adapter Contract v1.1

**Status:** browser selection prototype and software-only mechanical compatibility guard implemented. Live AI model, camera integration and hardware integration are NOT IMPLEMENTED / NOT TESTED.

## Purpose and prototype location
The console demonstrates operator-selected GREEN, YELLOW, BROWN, MIX and ALL modes. It accepts fruit-level detections from a future local perception adapter and applies deterministic selection rules. It does not train or execute a vision model.

Prototype: `prototypes/colour-selection-console/index.html`. Open the HTML file in a modern browser for a local UI demonstration. **Load demo detections** adds synthetic records only; these are not model output or harvest evidence.

## Adapter interface
A separately reviewed local integration may call:

```js
window.PUI89Console.setDetections({
  bunchId: "BUNCH-001",
  bunchComplete: true,
  detections: [
    { id: "FRUIT-001", bunchId: "BUNCH-001", className: "yellow", confidence: 0.93, visible: true }
  ]
});
```

Each detection requires a unique stable fruit ID, bunch ID, one of the canonical visual classes (`young_green`, `mature_green`, `yellow`, `brown_aging`) or `unknown`, numeric confidence from 0 to 1, and boolean visibility. The payload requires a bunch ID and an explicit `bunchComplete` boolean. This completeness flag is an upstream assertion, not something the UI can independently verify. Unknown, occluded, low-confidence or unmatched fruit are never treated as confirmed matches.

The prototype uses a 0.75 confidence threshold for demonstration only. It is not a validated operational threshold.

Read the current operator selection and compatibility assessment:

```js
window.PUI89Console.getSelection();
// { mode, classes, selectedIds, cuttingMode, bunchId, bunchComplete,
//   mechanicalCompatible, mechanicalReason }
```

The adapter must be local-first and must not upload orchard images. Before any operational use, record exact model/version, weight source and licence, weight hash, input preprocessing, camera calibration where applicable, class mapping, confidence calibration, runtime, hardware, dataset/annotation version and failure states in the product evidence register.

## Operator selection
- GREEN = `young_green` + `mature_green`
- YELLOW = `yellow`
- BROWN = `brown_aging`
- MIX = exactly the classes checked by the operator
- ALL = all four classes

MIX is not ALL. An empty MIX selection selects nothing. Changing the command or MIX class set invalidates the previous scan.

## Cutting strategy and compatibility guard
The operator must explicitly choose one strategy for the dry-run:

1. **Whole bunch:** one cut at the shared bunch attachment releases the entire bunch. The dry-run is blocked unless the payload declares the bunch complete, every detection belongs to the same bunch, and every recorded fruit is visible, known, at or above the demonstration confidence threshold, and matches the selected command. The software cannot independently prove that the detector found every fruit; `bunchComplete` is an upstream assertion requiring future validation.
2. **Individual fruit:** selected fruit may enter a dry-run plan only as a proposed individually addressable stalk/peduncle cut. This does not prove that an individual-fruit end-effector exists or works. Non-selected fruit must remain attached in the future mechanical design.

A single shared-stem cut cannot selectively detach only some fruits. The guard is a software planning check, not a mechanical or safety interlock.

## Safety and actuation boundary
This prototype has no live camera, AI inference, robot, cutter, PLC, safety controller or actuator command. Browser checkboxes are not safety-rated. The dry-run action only creates a local demonstration record. Production architecture must separate perception, planning, independent machine safety and actuator control. Independent hardware safety controls must own emergency stop, guarding, safe power removal, person/obstacle exclusion, arm workspace limits, bunch retention and fault recovery. Never wire the browser UI directly to a cutter.

## Acceptance checks for this software prototype
- Five operator commands follow their specified class sets.
- MIX starts empty and only includes explicitly checked classes.
- Changing command or MIX set clears prior detections.
- Unknown, low-confidence and occluded fruit are not selected.
- Adapter rejects malformed IDs, classes, confidence values, visibility flags or missing bunch metadata.
- Whole-bunch dry-run is blocked unless completeness is asserted and every fruit in the bunch matches.
- Individual-fruit dry-run identifies the requirement for separately addressable stalk cuts.
- No actuator command is sent.

**Evidence boundary:** this change implements a browser-side compatibility guard only. It does not establish complete-bunch detection, real AI accuracy, a physical cutting mechanism, safety validation or field harvesting performance.
