---
kit_id: "archive-register-parts-crosswalk-room"
status: draft
review_date:
---
# Archive Finding Aid Folder Version Crosswalk Worksheet

> [!info] Review synthetic stable folder location transitions across explicit old/new versions and move evidence.

## Scope (explicit)
- collection:
- old_version:
- new_version:

### expected_folders
| requirement_id | folder | old_series | old_box | old_slot | new_series | new_box | new_slot | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### current_observations
| observation_id | collection | folder | version | series | box | slot | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### move_records
| move_id | collection | folder | from_version | from_series | from_box | from_slot | to_version | to_series | to_box | to_slot | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

### Results
| key | state | new_location | evidence_refs |
|---|---|---|---|
| | | | |

known_required_count:  
assessed_count:  
moved_count:  
unchanged_count:  
held_count:  
duplicate_slot_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Synthetic collection, stable folder aliases, explicit distinct old/new version. Unique exact folder key with declared old/new series/box/slot, integer positive slot1..50. Admin/ref required; known missing admin stays denominator, partial missing key separate, blank ignored. Duplicate folder or old/new location conflict same collection/version held; same slot in distinct box/version allowed. No actual renumbering, moves or archive access.
- [ ] Independent current observation type observation, unique admin/evidence, exact collection/folder/new version and expected new location, explicit moved or unchanged. Scan all observed new series/box/slot claims for duplicate location conflicts. Wrong version/scope/location, stale, unknown type/state, duplicate/reused evidence held; extras/unlinked separate.
- [ ] If location changes require one unique independent move type move with exact collection/folder and old version/location plus new version/location linkage, admin/ref. Correct final location with wrong prior box/version held. If old/new location identical require explicit unchanged and no move record; no fabricated event. Contradictory move held. Exact moved/unchanged count separately, held new location null. Known denominator incl held; list duplicate current slot diagnostics, no actual archive action.

## Counterexamples
- Correct final folder location; move cites incorrect old box: Held prior link, unlike current-location-only rule.
- Unchanged explicit with no move: Qualifies; spurious move held.
- Duplicate new location same collection/version: Hold all affected; different box reuse allowed.
- Missing admin/unknown/partial/blank: Known held, partial separate, blank ignored.

## Links
- [[Templates/Archive Accession Range Disposition Coverage Worksheet|Archive Accession Range Disposition Coverage Worksheet]]
- [[Templates/Archive Multipart Parent Ordinal Coverage Worksheet|Archive Multipart Parent Ordinal Coverage Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
