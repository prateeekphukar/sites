---
kit_id: "digital-package-start-node-reachability-audit-room"
status: draft
review_date:
---
# Digital Buyer Same Route Capability Conjunction Worksheet

> [!info] Audit synthetic opaque capability requirements per alternative route, never pool across routes.

## Scope (explicit)
- release:
- revision:
- scenario:
- complete_route_inventory:

### required_capabilities
| capability_admin_id | capability | requirement_ref |
|---|---|---|
| | | |

### expected_routes
| route_admin_id | route | requirement_ref |
|---|---|---|
| | | |

### capability_observations
| observation_id | release | revision | scenario | route | capability | state | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### Results
| key | state | supported_count | unsupported_count | unknown_count | unsupported_capabilities | unknown_capabilities | evidence_refs |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

known_route_count:  
known_required_capability_count:  
eligible_route_count:  
union_supported_capability_count:  
held_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gates
- [ ] Synthetic release/revision/scenario, explicit complete expected alternative route IDs and distinct required opaque capability IDs; unique admin/ref. Known key missing admin stays denominator held, partial logical key separate, blank ignored. Duplicate or unknown required/route inventory holds affected. No actual app/account/software compatibility, legal/license, prices or access claims.
- [ ] For each route×required capability exact singleton observation type observation, matching release/version/scenario, unique ID/evidence, explicit SUPPORTED/UNSUPPORTED/UNKNOWN. Missing observation counts unknown (held), explicit unknown assessed as unresolved; duplicates/extra/stale/wrong scope held, unknown type/state held. Never inherit supported from another route. Scan complete expected route × required set, no guessed capability.
- [ ] Per route supported, unsupported, unknown and explicit IDs. Fully eligible route only known valid admin, every required capability exactly one valid SUPPORTED, no unresolved/extra conflicts for that route, complete inventory. Separately union count capabilities supported by ≥1 qualifying route observation, diagnostic only never eligibility. Scope complete if at least one fully eligible route and no unresolved/inventory conflicts; explicit unsupported routes are not unknown. No compatibility promise or purchaser act.

## Counterexamples
- A OPEN/FREE not EDIT; B OPEN/EDIT not FREE: Union3 but zero routes eligible; unlike matrix aggregate.
- B FREE independently changed SUPPORTED: B eligible only complete exact evidence; route count1.
- Missing or UNKNOWN vs UNSUPPORTED: Unknown held distinct; unsupported known ineligible.
- Duplicate capability row or missing admin/partial/blank: Known denominator remains; held route; no pooling.

## Links
- [[Templates/Digital Package Start Node Reachability Audit Worksheet|Digital Package Start Node Reachability Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
