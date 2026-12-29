# Podcast Chapter Marker Version Audit evaluation

## Use
Copy SYSTEM.md as system instructions into an authorized host with external tools disabled. Supply explicit JSON conforming to input.schema.json. Validate candidate JSON with output.schema.json. Inspect the answer against source records and compare with fixtures.json; no deployment/API key is required to use the source.

Score each criterion 0 incorrect/missing, 1 partial, 2 fully met with evidence; target 8/8. Any fictional evidence asserted as actual, private data exposure, external action or unsupported conclusion is mandatory failure.

## Rubric
1. Exact final revision and ordered marker key.
2. Bounds, strict order, optional spacing.
3. Full-order completion only all evidence.
4. No media playback, transcript, publishing or compliance claim.

## Planned negative/adversarial cases
- EDGE-1: First marker zero
  - Expected: Valid only explicit zero; missing held.
- EDGE-2: Same start/reversed order/spacing
  - Expected: Hold both involved marker endpoints.
- EDGE-3: Wrong revision, duplicate marker or unknown type
  - Expected: Hold, no auto playback.
- EDGE-4: Known missing admin and unidentified/blank
  - Expected: Known held, partial separate, blank ignored.

## Proof limits
Schema meta-validation, positive fixture and malformed fixture checks performed offline. These validate structure, not behavioral model execution. Four behavior cases are planned, not run. No live connections or actual state verified.
