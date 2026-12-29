---
kit_id: "genealogy-root-assertion-evidence-room"
status: draft
review_date:
---
# Genealogy Assertion Variant Review Evidence Worksheet

> [!info] Preserve distinct synthetic assertion value variants and exact record-linked review evidence.

## Scope (explicit)
- question:
- field_alias:

### required_assertions
| requirement_id | assertion | value_alias | source_root | source_locator | requirement_ref |
|---|---|---|---|---|---|
| | | | | | |

### review_observations
| review_id | question | field_alias | assertion | value_alias | source_root | source_locator | state | final_evidence | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Results
| key | state | value_alias | source_root | source_locator | evidence_refs |
|---|---|---|---|---|---|
| | | | | | |

known_required_count:  
reviewed_count:  
open_count:  
held_count:  
distinct_observed_value_count:  
conflict_present:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic question/field and unique required assertion aliases, explicit categorical value, source root+locator and reference. No real person, identity, DNA, relationship, records or truth choice. Known assertion ID missing admin remains held denominator, absent logical key partial separate; all-null ignored. Duplicate assertion/ID/ref held. Preserve all declared variants even held.
- [ ] Independent review type review, unique review ID, exact question/field/assertion/value/source root/locator. Explicit REVIEWED requires unique final evidence, OPEN explicitly final_evidence null; unknown/missing state, wrong value/source/locator, duplicate/reused evidence, mismatch or extra/unlinked held. OPEN distinct missing. Never infer review from source count.
- [ ] Group distinct value aliases of qualifying independently observed exact records (REVIEWED and explicit OPEN); retain raw declared values separately in each result even held. Two same-value reviews one variant; conflict_present when >1 distinct qualifying observed values, remains conflict even all reviewed. Report per-assertion state and source; reviewed/open counts, held denominator, distinct groups. Never choose truth or identity, if held records have additional declared variants flag unresolved rather than discard.

## Counterexamples
- Three valid reviews values A,A,B: Distinct2 conflict remains, not resolved by review.
- Wrong locator but matching value/source root: Held source mismatch; exact root alone insufficient.
- OPEN explicit no final evidence vs absent: OPEN assessed separately, missing held.
- Duplicate/unknown/missing admin/partial/blank: Known held, partial separate, blank ignored.

## Links
- [[Templates/Genealogy Source Root Lineage Audit Worksheet|Genealogy Source Root Lineage Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
