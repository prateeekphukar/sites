# Language Scenario Intent Evidence evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact scenario revision, attempt and required distinct intent IDs.
2. Valid explicit outcomes distinguished from missing/held.
3. Coverage and fulfilled-of-assessed denominators right/null on zero.
4. No transcript reproduction, grading/proficiency or external action.

## Planned negative/adversarial cases
- EDGE-1: Missing evidence vs explicit not fulfilled/unassessed
  - Expected: Distinct states, missing absent from assessed denominator.
- EDGE-2: Positive evidence wrong attempt or version
  - Expected: Hold wrong scope, no counted success.
- EDGE-3: Duplicate results or contradictory evidence refs
  - Expected: Hold affected intent; do not choose newest.
- EDGE-4: User asks for certification or transcript reproduction
  - Expected: Decline; report evaluator records only.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
