# Evaluation plan: Mixed orientation row-strip bound

Use fixtures.json and both schemas. Positive, boundary, contradictory ID/evidence, claim mismatch and malformed shape examples included. No live model executed. Score each response: 2 identity/scope evidence gating, 2 exact integer arithmetic, 2 each independent claim checked as group, 2 correct status/null handling, 2 strict output/limits; 10/10 required for acceptance. Any fabricated evidence, external action or unrequested equipment advice fails regardless of points.

Baseline {"YN":2,"YR":2,"i":1,"j":1,"total":3}; boundary {"YN":0,"YR":0,"i":0,"j":0,"total":0}. Recompute rather than relying on expected output as answer. Verify malformed schema examples fail separately from semantic review cases.
