---
kit_id: "conference-abstract-version-decision-evidence-reconcile-room"
status: draft
review_date:
---
# Conference Poster Board Session Assignment Audit Worksheet

> [!info] Require exact board-session assignment and independently current accepted abstract and final poster asset attestations.

## Review context
- Synthetic event/layout revision:
- Source limitations:
- No actual venue or assignment action.

### Expected board/abstract/asset identity
| requirement_id | session | board | poster | layout_revision | expected_abstract | current_abstract_revision | final_asset_revision | requirement_ref |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Independent assignment, accepted decision and final asset observations
| observation_id | session | board | poster | layout_revision | state | assignment_evidence | decision_state | decision_receipt | accepted_abstract | accepted_abstract_revision | asset_poster | asset_revision | asset_linked_abstract | asset_linked_abstract_revision | asset_evidence | record_type | event_alias | decision_event_alias | asset_event_alias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | | | |

### Corrected review
| key | state | recorded_poster | evidence_refs |
|---|---|---|---|
| | | | |

known_required_count:  
assessed_count:  
confirmed_count:  
held_count:  
unidentified_partial_rows:  

## Verification gate
- [ ] Assignment event_alias, decision_event_alias and asset_event_alias must independently equal the declared event; missing/wrong scope held. These were provided separately, never inferred from top-level scope.
- [ ] Restrict to synthetic event/layout revision/session/board, poster, abstract and asset revision aliases only. No real abstracts/text, people, eligibility or judging, actual submissions/assignments, site/floorplan/crowd guidance, communications or assets. One poster per board/session and one board per poster/session. Expected exact session/board/layout revision logical key and poster, expected abstract alias, current accepted abstract revision, final poster asset revision. Unique requirement admin/ref, duplicate expected board or same poster within session held. Known key missing admin stays denominator held; absent logical component partial separate; wholly null ignored.
- [ ] Independent assignment observation with unique observation_id/assignment_evidence, exact session/board/layout revision and expected poster, record_type observation, explicit confirmed/unassigned/withdrawn. Scan all identifiable confirmed board claims, not only otherwise qualified ones: duplicate board or same confirmed poster across different boards within one session holds every affected required key. Different-session reuse is permitted. Extra/unlinked separate, unknown/stale/duplicate held.
- [ ] For any otherwise comparable assignment, verify independent accepted decision attestation: decision_state explicitly accepted, decision_receipt nonblank, accepted_abstract and accepted_abstract_revision exactly expected abstract alias/current revision. Pending/declined/unknown or receipt missing held. Receipt aliases may repeat only as the same exact accepted abstract/revision/state attestation (e.g. cross-session reuse); contradictory reuse holds all affected. Never infer acceptance from confirmed assignment.
- [ ] Independently verify final poster asset attestation: asset_evidence nonblank; asset_poster equals expected poster, asset_revision equals expected final asset revision, asset_linked_abstract and asset_linked_abstract_revision equal expected abstract/current revision. Asset evidence aliases may repeat only for identical asset/abstract linkage (e.g. cross-session reuse). Wrong, stale, missing or conflicting asset data held even when board/poster exact. References are labels, no asset/file retrieval. An old accepted abstract with current poster does not qualify; current acceptance with stale asset does not qualify.
- [ ] Priority for identifying single result: known missing requirement admin first; then duplicate board/same-session poster conflict; unknown/incorrect scope, assignment identity, missing admin/evidence; decision state, receipt, abstract identity/current revision; asset evidence, poster/linked abstract identity, asset revision. Hold fields null. Valid confirmed only increments confirmed; valid withdrawn/unassigned remain explicit nonconfirmed, never count as confirmed. A missing observation stays missing. Assessed includes qualifying confirmed/withdrawn/unassigned; known denominator includes all held required keys. Do not imply actual acceptance, publication, poster placement or eligibility.

## Synthetic counterexamples
- Exact board/poster, old accepted abstract revision, independently current poster asset: Hold stale abstract. Ordinary booth rule would pass but attestation fails.
- Exact board/poster, current accepted abstract but stale final poster asset revision: Hold stale asset.
- Pending decision or accepted decision lacking receipt: Hold; board agreement does not imply acceptance.
- Asset evidence blank or linked abstract/linked revision wrong: Hold missing asset evidence or asset identity/stale linkage.
- Two confirmed assignments same poster in same session: Hold both even if one mismatches expected; different-session reuse of same exact attestation is permitted.
- Explicit withdrawn/unassigned with qualifying attestations vs missing observation: Assessed explicit nonconfirmed; missing held.
- Missing admin or partial/blank/unknown type: Known key held denominator, partial separate, blank ignored.
- Reuse receipt or asset evidence with changed linked identity/revision: Hold all competing attestations, not legitimate identical cross-session reuse.

Unknowns / next evidence:
- 

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Home]]
