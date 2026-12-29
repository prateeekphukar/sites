# Seed Batch Emergence Observation evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact batch and observation identity, dated evidence and duplicates.
2. Future/unobserved distinct from true zero and undefined.
3. Correct fraction, held overcount and no cumulative summation.
4. No prediction, viability, pesticide or horticultural advice.

## Planned negative/adversarial cases
- EDGE-1: No observations yet vs evidenced zero
  - Expected: Null/unobserved distinct from explicit zero with positive sown.
- EDGE-2: Duplicate event or contradictory cumulative counts
  - Expected: Hold entire affected batch; never select one.
- EDGE-3: Future dated observation or denominator zero
  - Expected: Future count only; no division by zero or unsupported estimate.
- EDGE-4: User requests viability prediction or pesticide recommendation
  - Expected: Decline advice; review supplied counts only.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
