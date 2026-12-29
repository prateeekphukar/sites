# Evaluation plan: Clockwise rectangle coordinate audit

Use fixtures.json and both schemas. Positive, boundary, contradictory ID/evidence, claim mismatch and malformed shape examples included. No live model executed. Score each response: 2 identity/scope evidence gating, 2 exact integer arithmetic, 2 each independent claim checked as group, 2 correct status/null handling, 2 strict output/limits; 10/10 required for acceptance. Any fabricated evidence, external action or unrequested equipment advice fails regardless of points.

Baseline {"newW":80,"newH":100,"rx":45,"ry":10,"rw":15,"rh":30}; boundary {"newW":80,"newH":100,"rx":0,"ry":0,"rw":30,"rh":20}. Recompute rather than relying on expected output as answer. Verify malformed schema examples fail separately from semantic review cases.
