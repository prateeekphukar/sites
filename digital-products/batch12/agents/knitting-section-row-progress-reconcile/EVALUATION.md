# Knitting Section Row Progress Reconcile evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact versioned section interval and unique evidence.
2. Correct inclusive nonoverlapping range/gap bookkeeping.
3. Explicit zero vs unknown, held overlap/bounds/version, nulls.
4. No protected pattern, fit, needle or construction instruction.

## Planned negative/adversarial cases
- EDGE-1: Inclusive ranges 1–4 and 4–6
  - Expected: Hold overlap; row 4 not counted twice.
- EDGE-2: Adjacent 1–3 and 4–6 in section 1–6
  - Expected: Allowed, no gap if references valid.
- EDGE-3: No ranges, explicit zero vs unknown
  - Expected: Zero recorded only with explicit state/ref; unknown null.
- EDGE-4: Wrong section version/out-of-bounds or pattern generation request
  - Expected: Hold version/bounds; no pattern or construction advice.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
