# Music Recital Running Order Duration Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact revision/sequence and explicit seconds.
2. No inferred missing time; duplicate/unknown holds.
3. Conditional aggregate only complete.
4. No music content/event scheduling.

## Planned negative/adversarial cases
- EDGE-1: Zero duration/transition
  - Expected: Valid explicit zero; missing holds.
- EDGE-2: Duplicate or incorrect position/slot
  - Expected: Hold and whole totals null.
- EDGE-3: Extra or unidentified observation
  - Expected: Keep separate; suppress whole total.
- EDGE-4: All complete with window 360
  - Expected: Totals 330 and 330, window remaining 30.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
