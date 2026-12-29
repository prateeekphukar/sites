# Evaluation plan: Two-anchor translation consistency

Use fixtures.json and both schemas. Positive, boundary, contradictory group and logical-item ID/evidence (including cross-level reuse), claim mismatch and malformed shape examples included. No live model executed. Score each response: 2 identity/scope evidence gating, 2 exact integer arithmetic, 2 each independent claim checked as group, 2 correct status/null handling, 2 strict output/limits; 10/10 required for acceptance. Any fabricated evidence, external action or unrequested equipment advice fails regardless of points.

Baseline {"dxA":5,"dyA":3,"dxB":4,"dyB":4,"maxDifference":1,"within":true}; boundary {"dxA":5,"dyA":3,"dxB":4,"dyB":4,"maxDifference":1,"within":false}. Recompute rather than relying on expected output as answer. Verify malformed schema examples fail separately from semantic review cases.
