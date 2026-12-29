---
kit_id: "digital-edition-logical-item-format-count-reconcile-room"
status: draft
review_date:
---
# Digital Edition Logical Item Format Count Reconcile Worksheet

> [!info] Compare synthetic advertised logical item count to exact declared item-format delivery matrix.

## Scope (explicit)
- edition:
- revision:
- claimed_logical_count:
- complete_inventory:

### required_items
| item_admin_id | item | revision | requirement_ref |
|---|---|---|---|
| | | | |

### required_item_formats
| requirement_id | item | format_alias | revision | requirement_ref |
|---|---|---|---|---|
| | | | | |

### delivered_files
| file_id | edition | item | format_alias | revision | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | observed_file_count | evidence_refs |
|---|---|---|---|
| | | | |

declared_item_count:  
claimed_logical_count:  
claimed_count_matches:  
raw_file_count:  
known_required_pair_count:  
exact_once_pair_count:  
fully_complete_item_count:  
held_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gates
- [ ] Synthetic edition/version and explicit complete inventory, nonnegative claimed logical item count. Separate unique declared base item aliases/admin/ref and required item×format matrix (format opaque alias, exact per item, nonempty set). Known item/pair missing admin retained denominator held; duplicates/stale/unknown required item/format held; partial key separate, blank ignored. No actual files, marketing claims or format compatibility.
- [ ] Delivered file_record unique file ID/evidence, exact edition/revision/base item/format alias. Raw file count counts nonblank submitted observed file rows including repeated combinations (diagnostic); duplicate file IDs/reused evidence invalid held, duplicate same item-format combination holds even distinct file IDs, missing/extra formats or unknown items held. No renaming or collapsing formats; never infer absent file.
- [ ] Per required pair report exact_once_recorded, duplicate or missing. Fully complete logical item only if all its required formats exactly once and valid, no duplicate/extra/invalid affecting item, valid item administration. Compare claimed count to number of distinct declared item IDs, independent of delivered file count. Readiness requires complete inventory, exact count, all logical items complete and no unresolved/extra/partial. No actual publication or compatibility guarantee.

## Counterexamples
- A/PDF twice, A/XLSX, B/PDF vs 2×2: Raw4 but exact-once2, A duplicate, B missing, fully complete0.
- Claim4 with two declared items: Claim mismatch independent of raw file count.
- Claim corrected to2 but matrix incomplete: Still held.
- Duplicate/stale/unknown/partial or missing admin: Known denom retained; no inferring absent format.

## Links
- [[Templates/Digital Workbook Blank Demo Role Parity Audit Worksheet|Digital Workbook Blank Demo Role Parity Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
