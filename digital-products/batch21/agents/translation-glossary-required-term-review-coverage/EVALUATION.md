# Translation Glossary Required Term Review Coverage evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact term key and both revisions/date.
2. Explicit outcome and review coverage distinctions.
3. Known required denom and optional/unlinked.
4. No actual translation, terms, PII or quality claims.

## Planned negative/adversarial cases
- EDGE-1: Mismatch vs not reviewed vs missing
  - Expected: Mismatch reviewed, explicit not reviewed separate, missing held.
- EDGE-2: Wrong glossary or doc version/stale
  - Expected: Hold.
- EDGE-3: Duplicate/conflict or unknown type
  - Expected: Hold.
- EDGE-4: Missing admin/partial/blank/optional
  - Expected: Known required held, partial separate, blank ignored; optional separate.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
