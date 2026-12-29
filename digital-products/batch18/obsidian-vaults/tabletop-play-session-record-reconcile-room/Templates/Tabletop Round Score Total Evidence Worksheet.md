---
kit_id: "tabletop-play-session-record-reconcile-room"
template_type: "tabletop-round-score-total-evidence-worksheet"
status: draft
review_date:
tags:
  - template/tabletop-play-session-record-reconcile-room
---
# Tabletop Round Score Total Evidence Worksheet

> [!info] Reconcile explicitly supplied unitless signed score components for synthetic non-gambling play.

## Review context
- Review alias:
- Explicit scope / cutoff and timezone:
- Reviewer role:
- Source limitations:

## Working table
### Declared Totals
| total_id | session | game | revision | participant | declared_total | total_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Expected Rounds
| requirement_id | session | game | revision | participant | round | requirement_ref |
|---|---|---|---|---|---|---|
| | | | | | | |

### Score Observations
| score_id | session | game | revision | participant | round | points | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Results
| key | state | required_round_count | verified_round_count | declared_total | recorded_sum | difference | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Verification gate
- [ ] 1. Explicitly non-gambling only; synthetic session/game/revision/participant/round aliases, abstract unitless signed integer points including zero. Block any real identities, actual game names/rules, rankings/win determinations, stakes, betting, gambling, payouts or money.
- [ ] 2. Unique declared total scope key session/game/revision/participant, total admin/ref and signed integer amount. Known scope missing admin held; missing logical alias partial separately; wholly null ignored. Expected round logical key scope plus round label, unique requirement ID/ref; missing required round admin retains known denominator and holds scope. Duplicate total or baseline round key/ID/ref held. Empty required set not complete.
- [ ] 3. Each separate score type score, unique score ID/reference, exact full key, explicit signed integer points; zero valid, null missing. Duplicate/reused evidence, unexpected/extra/missing round, wrong revision/mixed scope or unknown type held. Partial with known scope reported separately and holds that scope. Never invent points, choose latest/favorable or apply game-specific rules.
- [ ] 4. Only if full unique required round set and evidence valid, compute sum and difference=recorded sum−declared total. Held sums/difference null; expected round count includes known missing admin, verified count excludes held. Match if difference zero; no ranking, winner, financial or betting advice. Report per scope, not pooled.

**Unknowns / next evidence required:**
- 

## Linked notes
- [[Templates/Reconciliation Review|Reconciliation Review]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
