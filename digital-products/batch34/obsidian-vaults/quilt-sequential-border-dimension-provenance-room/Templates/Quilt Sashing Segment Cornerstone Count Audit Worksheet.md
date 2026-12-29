---
kit_id: "quilt-sequential-border-dimension-provenance-room"
status: draft
review_date:
---
# Quilt Sashing Segment Cornerstone Count Audit Worksheet

> [!info] Review synthetic interior grid adjacency and intersection counts independent of outer boundaries.

## Explicit synthetic fields
- scope_alias:
- revision:
- admin_id:
- evidence:
- rows:
- columns:
- claimed_horizontal:
- claimed_vertical:
- claimed_cornerstone:

## Review fields
- horizontal:
- vertical:
- cornerstones:
- horizontal_difference:
- vertical_difference:
- cornerstone_difference:
- claims_match:

## Verification gate
- [ ] Original synthetic grid R,C1..100, explicit scope/revision, admin and independent claims/evidence. No actual quilt pattern, dimensions/cutting instructions, materials or art. Missing/duplicate/invalid metadata held; zero valid explicit claim.
- [ ] Count interior horizontal segment slots H=(R−1)×C, vertical V=R×(C−1), interior crossings=(R−1)×(C−1). Do not include outer borders or multiply all cells as corners. Singleton axes yield exact zeros (1×1 all zero). Distinguish horizontal vs vertical even if overall segments sum same.
- [ ] Compare each claimed count independently, signed difference calculated−claimed. All exact required; no technical fabrication or actual cutting/assembly guidance.

## Counterexamples
- 3×4: H8 V9 corners6.
- 1×1: All interior quantities zero explicit, valid.
- 1×4: H0 V3 corners0; outer edge not included.
- Swap horizontal/vertical claims: Held despite same total segments.

## Links
- [[Templates/Quilt Sequential Border Dimension Provenance Worksheet|Quilt Sequential Border Dimension Provenance Worksheet]]
- [[Templates/Quilt Block Grid Checkerboard Parity Audit Worksheet|Quilt Block Grid Checkerboard Parity Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
