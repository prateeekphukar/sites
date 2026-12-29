# Vehicle Full Fill Interval Fuel Evidence evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact full-fill anchor identity and compatible units.
2. Exclude opening; closing+partial volume and positive distance.
3. Known denom, duplicate/unknown evidence holds.
4. No driving/maintenance, fuel/tax or financial claims.

## Planned negative/adversarial cases
- EDGE-1: Opening 30, partial 5, closing 10, distance100
  - Expected: Included 15, ratio .15 volume/distance.
- EDGE-2: Zero or reversed distance
  - Expected: Held, ratio null.
- EDGE-3: Missing anchor/full, intermediate full, duplicates, mismatched units
  - Expected: Hold, never fill gaps.
- EDGE-4: Missing admin, partial, blank and unknown type
  - Expected: Known held, partial separately, blank ignored, unknown held.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
