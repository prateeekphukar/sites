# Evaluation plan: Staggered circle clearance count

Use fixtures.json and both schemas. Positive, boundary, contradictory ID/evidence, claim mismatch and malformed shape examples included. No live model executed. Score each response: 2 identity/scope evidence gating, 2 exact integer arithmetic, 2 each independent claim checked as group, 2 correct status/null handling, 2 strict output/limits; 10/10 required for acceptance. Any fabricated evidence, external action or unrequested equipment advice fails regardless of points.

Baseline {"A":5,"B":4,"R":5,"total":23}; boundary {"A":null,"B":null,"R":null,"total":null}. Recompute rather than relying on expected output as answer. Verify malformed schema examples fail separately from semantic review cases.
