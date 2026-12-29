---
kit_id: "manuscript-chapter-revision-word-count-reconcile-room"
status: draft
review_date:
---
# Manuscript Cross Reference Target Coverage Audit Worksheet

> [!info] Compare abstract reference occurrence mappings to independently recorded target inventory.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

### Expected
| requirement_id | occurrence | revision | expected_target | target_type | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### target_inventory
| target_id | type | revision | inventory_ref |
|---|---|---|---|
| | | | |

### Observed
| observation_id | occurrence | revision | resolved_target | target_type | target_revision | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Review
| key | state | observed_target | evidence_refs |
|---|---|---|---|
| | | | |

known_required_count:  
matched_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic manuscript project/revision with reference occurrence and target aliases only, no text, actual title, author, citations or bibliographic advice. Exact occurrence/revision logical key, requirement admin/ref. Expected target ID and explicit type figure/table/section. Known occurrence lacking admin remains held; partial missing logical key separate, blank ignored. Duplicate occurrence/ID/ref held.
- [ ] Explicit target inventory unique target ID/type/revision and inventory evidence ref. Duplicate target ID or ambiguous type/revision/ref holds all affected mappings; many distinct occurrence aliases may point to same unique valid target, not duplicate usage. Do not infer numbering.
- [ ] Independent observation type observation unique ID/ref, exact occurrence/revision, resolved target ID/type/version, both expected and observed target present as exact inventory identity. Orphan, mismatch of target ID/type/revision, duplicate/reused observation, stale/unknown type/missing evidence held; extras/unlinked separate. Exact unique matched record only counts; hold observed target null, retain distinct known denominator. No actual references, editorial or publication actions.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
