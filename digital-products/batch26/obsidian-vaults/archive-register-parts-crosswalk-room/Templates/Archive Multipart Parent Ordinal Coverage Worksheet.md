---
kit_id: "archive-register-parts-crosswalk-room"
status: draft
review_date:
---
# Archive Multipart Parent Ordinal Coverage Worksheet

> [!info] Compare required object part ordinals and unique physical part aliases with independent observations.

## Scope (explicit)
- accession:
- revision:

### expected_parents
| requirement_id | parent | revision | required_part_count | requirement_ref |
|---|---|---|---|---|
| | | | | |

### part_observations
| observation_id | accession | parent | revision | ordinal | part_alias | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Results
| key | state | required_count | missing_ordinals | duplicate_ordinals | conflicting_part_aliases | evidence_refs |
|---|---|---|---|---|---|---|
| | | | | | | |

known_parent_count:  
required_ordinal_count:  
complete_parent_count:  
held_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gate
- [ ] Synthetic accession/revision and parent ID only; no actual object handling or ownership/conservation. Each unique expected parent/revision key with explicit required part count integer1..50, unique admin/ref. Known parent missing admin stays denominator, partial missing key separate, blank ignored; duplicate expected parents/admin/ref held.
- [ ] Independent part observation type observation, unique observation ID/evidence and physical part alias, exact accession/revision+parent, integer ordinal1..N. Duplicate ordinal even distinct part IDs, same physical part alias across parents/ordinals, orphan/wrong parent, unknown type/stale/outside/extra/missing evidence held. Scan all known claims for repeated alias even if wrong parent or held; don't count quantity alone.
- [ ] For each parent report missing ordinals and duplicate ordinals by observed valid identifiable ordinal claims (diagnostic, not proof eligible). List part alias conflicts, hold parent on any duplicate/missing/excess/unlinked/conflict affecting it. Known missing admin stays held even all ordinals present. Complete parent only all required 1..N exactly once and every linked part alias unique with evidence. Entire complete rollup only explicit complete scope, no extra/unidentified and all parents valid. No actual accessioning or part advice.

## Counterexamples
- Two observations ordinal1 with required count2: Missing2, duplicate1, held despite correct quantity.
- Same physical part alias across different parent: Both held even ordinals otherwise complete.
- Out-of-range/orphan/unknown/duplicate evidence: Hold diagnostics, don't invent parent.
- Known admin missing and partial/blank: Known denom held, partial separate, blank ignored.

## Links
- [[Templates/Archive Accession Range Disposition Coverage Worksheet|Archive Accession Range Disposition Coverage Worksheet]]
- [[Templates/Archive Finding Aid Folder Version Crosswalk Worksheet|Archive Finding Aid Folder Version Crosswalk Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
