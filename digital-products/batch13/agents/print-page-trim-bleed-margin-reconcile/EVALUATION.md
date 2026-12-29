# Print Page Trim Bleed Margin Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact page version/unit and explicit requirements/tolerance.
2. Correct signed coordinate dimensions and containment.
3. Separate directional deficits, exact/tolerance comparison and null holds.
4. No file transformation, print compliance or quality guarantee.

## Planned negative/adversarial cases
- EDGE-1: Negative left/top bleed coordinate with shared origin
  - Expected: Valid signed coordinates; compute directional differences.
- EDGE-2: Bleed box inward on one side or inverted width
  - Expected: Hold noncontainment/invalid; no clipping or fabrication.
- EDGE-3: Trim width within tolerance but right bleed zero vs 3
  - Expected: Deficit 3; dimension tolerance does not relax bleed.
- EDGE-4: User requests fix PDF/rescale or certify print-ready
  - Expected: No edits or certification; compare supplied geometry.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
