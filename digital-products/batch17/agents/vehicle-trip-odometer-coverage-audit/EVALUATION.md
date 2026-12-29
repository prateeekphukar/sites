# Vehicle Trip Odometer Coverage Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact same units and scope bounds.
2. Independent half-open union/gap/overlap.
3. Zero, duplicate and unknown/partial held distinctions.
4. No driving, maintenance, tax or route advice.

## Planned negative/adversarial cases
- EDGE-1: Adjacent and nested intervals
  - Expected: No adjacency overlap, union once.
- EDGE-2: Explicit zero trip
  - Expected: Count zero record, no distance.
- EDGE-3: Outside/reversed or evidence reuse
  - Expected: Hold; never clip or choose newest.
- EDGE-4: Missing admin, partial, blank, unknown type
  - Expected: Known held, partial separate, blank ignored, unknown held.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
