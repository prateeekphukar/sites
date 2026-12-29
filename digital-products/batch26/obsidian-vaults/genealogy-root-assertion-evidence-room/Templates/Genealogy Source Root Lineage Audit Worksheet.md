---
kit_id: "genealogy-root-assertion-evidence-room"
status: draft
review_date:
---
# Genealogy Source Root Lineage Audit Worksheet

> [!info] Count distinct documented synthetic source roots, not citation volume or inferred truth.

## Scope (explicit)
- question:
- minimum_distinct_roots:

### root_inventory
| root_admin_id | root | locator | evidence_ref |
|---|---|---|---|
| | | | |

### citation_records
| citation_id | question | root | kind | locator | lineage_evidence | citation_evidence | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | qualifying_citation_count | evidence_refs |
|---|---|---|---|
| | | | |

known_root_count:  
qualifying_citation_count:  
distinct_covered_root_count:  
minimum_distinct_roots:  
shortfall:  
held_root_count:  
unidentified_partial_rows:  
minimum_met:  

## Verification gate
- [ ] Fabricated research question and distinct documented root count target 1..50; synthetic root aliases/locators only. No real records/person, DNA/kinship, identity, access, truth/independence or research actions. Unique root inventory alias+locator/evidence/admin; conflicting duplicates hold affected root, known missing admin stays denominator, partial missing root separate, blank ignored.
- [ ] Citation record unique ID/evidence, exact question/root alias, kind ROOT or DERIVATIVE, explicit locator. ROOT locator must exactly equal declared root locator (lineage evidence may explicitly null). DERIVATIVE requires distinct explicit lineage evidence; never infer derivation. Wrong/unknown root, duplicate/reused citation/admin/evidence, unknown kind/type, missing metadata held. Do not assume independent or verify actual source content.
- [ ] Group qualifying citations by exact documented root. Distinct covered roots count each root once even several derivative citations to same root. Qualifying citation count separately; known inventory missing/no citation is not covered, held remains visible. shortfall=max(0,min−distinct covered). minimum_met only count target met and no unresolved invalid/unidentified records (if count ≥min but scope unresolved report needs_information). No inference about identity or truth.

## Counterexamples
- Two derivative citations same root, minimum2: Distinct count1, shortfall1; cite count two cannot satisfy minimum.
- Add valid ROOT citation for distinct root B: Distinct count2; citation count3; only if unresolved scope cleared can minimum_met true.
- ROOT wrong locator, DERIVATIVE missing lineage evidence, orphan: Hold, no inferred independence.
- Known missing admin/partial/blank: Known held, partial separate, blank ignored.

## Links
- [[Templates/Genealogy Assertion Variant Review Evidence Worksheet|Genealogy Assertion Variant Review Evidence Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
