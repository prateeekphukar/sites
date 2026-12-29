# Translation Word Count Category Total Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact analysis report and disjoint complete expected set.
2. Nonnegative whole counts including zero.
3. Conditional sum/difference, held and partial distinction.
4. No actual text, translations, pricing or linguistic quality.

## Planned negative/adversarial cases
- EDGE-1: Explicit zero category vs absent
  - Expected: Zero qualifies; missing suppresses total.
- EDGE-2: Duplicate category/unknown type/mixed report
  - Expected: Hold, no summing.
- EDGE-3: Attestation false or extra category
  - Expected: Hold coherent total.
- EDGE-4: Known admin missing, partial and blank
  - Expected: Known held denominator, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
