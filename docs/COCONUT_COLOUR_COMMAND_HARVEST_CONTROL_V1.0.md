# Colour-Command Coconut Harvest Control — Product Requirement v1.0

**Status:** SPECIFIED / proposed product behaviour. Not implemented in hardware, not field-tested, and not validated.
**Product:** PUI89 Coconut Harvest AI
**Core principle:** Human Chooses. AI Detects. Robot Cuts.

## 1. Operator control

The operator chooses a harvest mode on the machine's local control panel:

| Operator command | AI selection rule |
|---|---|
| GREEN | Select visible coconuts classified as Young Green or Mature Green only when the operator's configured target includes that class. |
| YELLOW | Select only coconuts classified as Yellow. |
| BROWN | Select only coconuts classified as Brown. |
| MIX | Select any operator-configured combination of the four classes. MIX is a configurable subset, not automatically ALL. |
| ALL | Include all four classes: Young Green, Mature Green, Yellow and Brown. |

The control must show the selected mode clearly before operation. MIX must display the exact operator-selected subset; ALL always includes all four classes. GREEN always means Young Green + Mature Green. The five commands are GREEN, YELLOW, BROWN, MIX and ALL.

## 2. Per-fruit perception and selection

1. Camera observes the standing coconut palm and bunch.
2. AI detects the bunch and identifies/segments individual visible coconuts.
3. AI assigns each fruit one of the four visual classes: Young Green, Mature Green, Yellow, Brown, or an abstention state (uncertain/occluded).
4. AI compares each fruit's class with the operator's selected mode.
5. Console displays selected and non-selected fruit, class, confidence/uncertainty, and bunch identity.
6. Only selected fruit may enter the cutting plan. Uncertain, obscured, out-of-view or mismatched fruit must not be selected.

**Important:** the operator's colour command controls the selection target. The AI does not choose a different target colour on the operator's behalf. Colour is a visual category, not proof of biological maturity or eating/processing quality.

## 3. Cutting and bunch-geometry constraint

Selection is fruit-level; cutting mechanics must match that selection:

- If the mechanism cuts an individual fruit/stalk, it may cut only the fruit selected by the colour command.
- If the mechanism makes one cut at the shared bunch attachment (peduncle), the entire bunch is detached. That action cannot selectively leave non-target fruits attached.
- Therefore, a one-cut whole-bunch mechanism is compatible with MIX for a bunch whose included fruits are all accepted by the MIX rule. It is **not** equivalent to selective single-colour fruit cutting when other colours remain on that bunch.
- The mechanical architecture must explicitly choose and validate individual-fruit cutting, whole-bunch cutting, or both. Do not claim selective cutting capability until the relevant end-effector and tests prove it.

## 4. Operator workflow

**Select mode → Scan bunch → Review AI selections → Confirm cut → Safety interlocks → Cut → Verify result → Log outcome.**

The local console records operator, time, mode, selected class set, bunch/fruit IDs, AI output, uncertainty, safety-check results, cut command, completion/failure and post-cut verification.

## 5. Safety requirements

- A colour match alone must never bypass reachability, obstacle/person detection, tool-state checks, bunch support/retention, guarded-tool requirements, emergency stop or safe-state interlocks.
- No cut if people enter the hazard zone, the target is occluded/ambiguous, the arm is outside its validated workspace, the bunch is unsupported, or a required sensor/interlock is unavailable.
- Operator confirmation is required before each cutting action during the prototype/validation phase.
- Loss of camera, communications or power must result in a defined safe stop; never continue a stale cut plan.
- Cutting is disabled by default until the physical machine's independent safety system is commissioned and verified.

## 6. Minimum acceptance tests (not yet run)

- YELLOW mode selects yellow-labelled fruit and excludes other classes.
- BROWN mode selects brown-labelled fruit and excludes other classes.
- GREEN mode follows the configured green-stage inclusion exactly.
- MIX selects the configured multiple classes within one bunch and excludes all other classes.
- Occluded/uncertain fruit is abstained from, not guessed.
- Changing mode invalidates any previous selection plan and requires a fresh scan/review.
- A bunch-level cut is blocked when the requested selection implies leaving non-target fruit attached but the end-effector can only detach the whole bunch.
- Safety-interlock failure blocks cutting and records the reason.

## 7. Evidence boundary

This document specifies intended behaviour only. No colour detector, operator console, robotic arm, cutter, interlock integration, selective cut, mixed-bunch cut, field accuracy or successful harvest is claimed as implemented or tested. Real-orchard images, verified rights, annotations, hardware design and supervised test evidence are still required.

## 8. Out of scope

DNA/genetic analysis, cultivar breeding/selection, cultivar identification as a product feature, and factory sorting automation are outside this product requirement. Orchard workers/owners may collect and sort harvested coconuts at the factory as their downstream workflow.
