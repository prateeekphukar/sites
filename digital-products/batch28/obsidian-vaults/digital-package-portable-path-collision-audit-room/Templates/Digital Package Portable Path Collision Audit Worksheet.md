---
kit_id: "digital-package-portable-path-collision-audit-room"
status: draft
review_date:
---
# Digital Package Portable Path Collision Audit Worksheet

> [!info] Review fictional relative path metadata for conservative canonical equality and whole-component prefix collisions.

## Scope (explicit)
- release:
- revision:
- inventory_complete:

### file_records
| file_id | release | revision | relative_path | evidence | record_type |
|---|---|---|---|---|---|
| | | | | | |

### Results
| key | state | canonical_destination | conflicting_ids | evidence_refs |
|---|---|---|---|---|
| | | | | |

known_record_count:  
valid_path_count:  
canonical_destination_count:  
clear_count:  
collision_count:  
invalid_record_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gates
- [ ] Synthetic release/version and explicit complete list only; unique file record IDs and evidence, exact scope/type file_record. No actual paths/files, construction/opening/extraction, security or OS compatibility claims. Inventory_complete false holds full scope. Known logical path record with admin missing retained as known held; partial missing logical key separate, blank ignored; duplicate ID/ref held.
- [ ] Conservative ASCII relative path profile: exactly 1–4 slash-separated nonblank components, each only A–Z a–z 0–9 underscore hyphen dot, no leading/trailing dot, whitespace, backslash, colon, absolute path, empty, dot or dotdot. For each component base before first dot, case-insensitive reject CON PRN AUX NUL COM1–COM9 LPT1–LPT9 including extensions. Any other syntax held; do not open/normalize actual filesystem paths.
- [ ] For valid strings only canonical=ASCII lowercase each component joined by literal /; compare all canonical destinations for duplicate equality and proper prefix at component boundary (a versus a/... not apple). Mark all conflicting records. If both collision types apply, list all conflicting IDs, single state case collision first. Count distinct valid canonical destinations even conflicted, clear only valid no other conflict; invalid path canonical null. Complete scope only all clear and inventory affirmed, no invalid/unidentified. Not actual OS validator or extraction advice.

## Counterexamples
- Docs/Guide.pdf and docs/guide.pdf: Distinct originals, canonical duplicate, both held.
- README and README/Guide: Whole-component file prefix conflict both held; README2 not prefix.
- CON.txt, empty, dotdot, unsupported separator: Invalid profile held; no normalization to qualify.
- Incomplete list, missing admin/partial/blank: Incomplete scope held; partial separate, blank ignored.

## Links
- [[Templates/Digital Package Measured Attachment Byte Budget Worksheet|Digital Package Measured Attachment Byte Budget Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
