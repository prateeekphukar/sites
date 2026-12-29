# Music Practice Tempo Condition Evidence evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact target and attempt condition.
2. Explicit BPM/quality comparison and zero minutes.
3. Distinct denominator and holds.
4. No music content or training/health advice.

## Planned negative/adversarial cases
- EDGE-1: Same BPM but lower explicit quality
  - Expected: Not met, not held.
- EDGE-2: Wrong revision/context/beat unit
  - Expected: Hold, never infer conversion.
- EDGE-3: Explicit zero minutes vs missing
  - Expected: Zero comparable if other gates valid; null held.
- EDGE-4: Duplicate/unknown type/missing admin/partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
