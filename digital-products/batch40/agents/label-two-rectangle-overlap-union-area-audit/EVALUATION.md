# Evaluation plan: Two rectangle overlap union

Use fixtures.json and both schemas. Positive, boundary, contradictory group and logical-item ID/evidence (including cross-level reuse), claim mismatch and malformed shape examples included. No live model executed. Score each response: 2 identity/scope evidence gating, 2 exact integer arithmetic, 2 each independent claim checked as group, 2 correct status/null handling, 2 strict output/limits; 10/10 required for acceptance. Any fabricated evidence, external action or unrequested equipment advice fails regardless of points.

Baseline {"iw":20,"ih":20,"overlap":400,"union":2800,"uncovered":7200}; boundary {"iw":0,"ih":20,"overlap":0,"union":3200,"uncovered":6800}. Recompute rather than relying on expected output as answer. Verify malformed schema examples fail separately from semantic review cases.
