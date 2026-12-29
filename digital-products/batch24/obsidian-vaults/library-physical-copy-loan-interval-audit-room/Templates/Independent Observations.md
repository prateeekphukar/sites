---
kit_id: "library-physical-copy-loan-interval-audit-room"
status: draft
review_date:
---
# Independent Observations

> [!info] Record independent supplied evidence.

## Review context
- Synthetic scope/revision:
- Source limits:
- Cutoff (if declared):

| observation_id | loan | copy | revision | checkout | actual_return | state | evidence_ref | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |


## Verification gate
- [ ] Independent observation type observation exact scope, unique admin/evidence. Explicit state returned needs checkout and actual_return dates ≤ cutoff, strict actual_return>checkout; active requires checkout≤cutoff and actual_return null explicitly. Half-open recorded interval returned [checkout,return), active [checkout,cutoff+1 local day). Unknown state/type, missing return for returned, future/reversed/duplicate/stale evidence held; no timezone guesses. Unmatched/extra separate.

Unknowns / next evidence:
- 

## Links
- [[Templates/Baseline Scope and Keys|Baseline Scope and Keys]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Home]]
