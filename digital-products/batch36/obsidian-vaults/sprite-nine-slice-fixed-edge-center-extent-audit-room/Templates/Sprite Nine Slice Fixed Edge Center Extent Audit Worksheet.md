---
kit_id: "sprite-nine-slice-fixed-edge-center-extent-audit-room"
status: draft
review_date:
---
# Sprite Nine Slice Fixed Edge Center Extent Audit Worksheet

> [!info] Review fictional fixed-edge and center extents under explicit axis arithmetic without engine behavior claims.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- source_width:
- source_height:
- target_width:
- target_height:
- left:
- right:
- top:
- bottom:
- claimed_source_center_width:
- claimed_source_center_height:
- claimed_target_center_width:
- claimed_target_center_height:

## Review fields
- source_center_width:
- source_center_height:
- target_center_width:
- target_center_height:
- target_collapsed_x:
- target_collapsed_y:
- claim_deltas:
- claims_match:

## Verification gate
- [ ] Synthetic abstract 9-slice geometry only, explicit source positive W/H and target nonnegative W/H≤1e6 px, integer L/R/T/B≥0≤1e6, independent source/target center claims incl zero, strict scope/revision/admin/evidence. No actual images/sprites/UI rendering, engine behavior or scaling instructions. Invalid/unknown/duplicate metadata held, zero edge valid explicit.
- [ ] Fixed horizontal edge sum=L+R, vertical=T+B. Source center W=srcW−edge sum, H analog; both strictly positive required. Target center W=tgtW−sum H analog; both nonnegative required; center 0 allowed collapsed under THIS abstract arithmetic contract, not an engine promise. Negative target center held; never clamp or scale edges.
- [ ] Compare each independent claimed extent source W/H and target W/H, deltas calculated−claimed. Every axis matches needed. Report collapsed axis flags based on target center==0. No actual stretching, artwork or runtime behavior guarantee.

## Counterexamples
- src32×24 tgt50×30 edges5/7/4/6: Source centers20×14, target38×20.
- Claim target height19: Mismatch+1, held.
- Target equal edge sums: Explicit center0 allowed under abstract contract, not engine guarantee.
- Source center0 or target negative extent: Held, no clamp or engine interpretation.

## Links
- [[Templates/Sprite Padded Rectangle Disjoint Bounds Audit Worksheet|Sprite Padded Rectangle Disjoint Bounds Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
