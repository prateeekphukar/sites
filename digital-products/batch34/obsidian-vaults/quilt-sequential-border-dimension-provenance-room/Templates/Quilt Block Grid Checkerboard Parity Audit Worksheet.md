---
kit_id: "quilt-sequential-border-dimension-provenance-room"
status: draft
review_date:
---
# Quilt Block Grid Checkerboard Parity Audit Worksheet

> [!info] Audit supplied fictional block-count parity in a bounded rectangular abstract grid.

## Explicit synthetic fields
- scope_alias:
- revision:
- admin_id:
- evidence:
- rows:
- columns:
- top_left:
- claimed_a:
- claimed_b:

## Review fields
- total_cells:
- calculated_a:
- calculated_b:
- a_difference:
- b_difference:
- claims_match:

## Verification gate
- [ ] Original fictional abstract checkerboard count only: explicit scope/version, unique admin/evidence alias, integer rows and columns1..100, top-left A/B, independent nonnegative claimed A/B counts. No actual patterns/art, material cutting, design or purchasing advice. Missing/duplicate administration, unsupported scope, blank or malformed fields held; true zero distinct missing.
- [ ] Total R*C. Starting label count ceil(total/2), other floor(total/2), because parity grid alternates and imbalance only when both dimensions odd. If top-left B, B gets ceil; A floor. If even total both equal. Exact integer arithmetic, no physical layout or pattern creation.
- [ ] Compare calculated A and B independently (calculated−claimed). Claim total matching total is insufficient; swapped counts held when unequal. Report both and total only arithmetic.

## Counterexamples
- 3×5 top-left B: A7 B8.
- Claims A8 B7: Same total15 wrong parity allocation, held.
- Even dimension: Equal counts; explicit starting alias valid.
- Missing or invalid dimensions/start/administration: Blocked or held; no inferred value.

## Links
- [[Templates/Quilt Sequential Border Dimension Provenance Worksheet|Quilt Sequential Border Dimension Provenance Worksheet]]
- [[Templates/Quilt Sashing Segment Cornerstone Count Audit Worksheet|Quilt Sashing Segment Cornerstone Count Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
