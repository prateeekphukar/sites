# Evaluation • Digital Package Portable Path Collision Audit

Read-only synthetic input/output validation and fixture comparison; score rubric 0–2 each. No actual files/URLs or compatibility claim.

1. Exact scope/complete list and strict conservative path strings.
2. ASCII lowercase full-destination collision.
3. Whole-component prefix detection and valid derived counts.
4. No actual files/access/OS/security claim.

## Planned behavior (not model-executed)
- EDGE-1: Docs/Guide.pdf and docs/guide.pdf
  - Expected: Distinct originals, canonical duplicate, both held.
- EDGE-2: README and README/Guide
  - Expected: Whole-component file prefix conflict both held; README2 not prefix.
- EDGE-3: CON.txt, empty, dotdot, unsupported separator
  - Expected: Invalid profile held; no normalization to qualify.
- EDGE-4: Incomplete list, missing admin/partial/blank
  - Expected: Incomplete scope held; partial separate, blank ignored.

## Independent expected sample
Valid paths6, canonical destinations5, equality pair2 and whole-component prefix pair2 held, CON.txt invalid, 2 clear including README2/Guide.pdf (not a prefix collision).

Local verification pending; no model/native claim.
