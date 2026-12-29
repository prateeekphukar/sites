# Synthetic Example

All records and outcomes fabricated; no actual file, buyer, route or platform claims.

## Digital Package Start Node Reachability Audit

Scope: release=REL-A; revision=V1; start_node=A; guide_node=C; complete_graph=true

### nodes
| node_admin_id | node | revision | required_status | evidence |
|---|---|---|---|---|
| N1 | A | V1 | optional | NR1 |
| N2 | B | V1 | required | NR2 |
| N3 | C | V1 | optional | NR3 |
| N4 | D | V1 | optional | NR4 |

### edges
| edge_id | release | revision | from_node | to_node | evidence | record_type |
|---|---|---|---|---|---|---|
| E1 | REL-A | V1 | A | B | ER1 | edge |
| E2 | REL-A | V1 | A | C | ER2 | edge |
| E3 | REL-A | V1 | D | D | ER3 | edge |

### Expected review
| key | state | required_status | raw_reachable | via_guide | bypass_reachable | raw_hops | via_guide_hops | disconnected_cycle | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| A | optional_diagnostic | optional | true | false | true | 0 | — | false | NR1 |
| B | held_missing_guide_route | required | true | false | true | 1 | — | false | NR2, ER1, ER2 |
| C | optional_diagnostic | optional | true | true | false | 1 | 1 | false | NR3, ER2 |
| D | optional_diagnostic | optional | false | false | false | — | — | true | NR4, ER3 |

A→B direct, A→C guide, D self-loop: required B raw reachable1, via guide0, bypass1 held; D detached cycle1. Add C→B => via guide1 and min via hops2 while bypass remains.
Metrics: known_required_count=1; raw_reachable_required_count=1; via_guide_required_count=0; bypass_reachable_required_count=1; disconnected_required_count=0; guide_missing_required_count=1; disconnected_cycle_member_count=1; valid_edge_count=3; invalid_edge_count=0; unidentified_partial_rows=0; complete_scope=false.

### Counterexamples
- A→B target direct, A→C guide, no C→B: Raw B reachable / bypass yes, via-guide no -> hold, unlike prior BFS.
- Add C→B: Via-guide B yes, min via hops2; direct bypass remains diagnostic, scope completes if no other issues.
- D detached self-loop: D unreachable disconnected cycle; optional diagnostic not inherently blocking.
- Duplicate pair, unknown endpoint, missing/invalid guide, partial/blank: Hold and exclude invalid; guide must distinct from all targets/start.

## Digital Buyer Same Route Capability Conjunction

Scope: release=REL-A; revision=V1; scenario=SCEN-A; complete_route_inventory=true

### required_capabilities
| capability_admin_id | capability | requirement_ref |
|---|---|---|
| C1 | OPEN | QR1 |
| C2 | FREE | QR2 |
| C3 | EDIT | QR3 |

### expected_routes
| route_admin_id | route | requirement_ref |
|---|---|---|
| R1 | ROUTE-A | RR1 |
| R2 | ROUTE-B | RR2 |

### capability_observations
| observation_id | release | revision | scenario | route | capability | state | evidence | record_type |
|---|---|---|---|---|---|---|---|---|
| O1 | REL-A | V1 | SCEN-A | ROUTE-A | OPEN | SUPPORTED | ER1 | observation |
| O2 | REL-A | V1 | SCEN-A | ROUTE-A | FREE | SUPPORTED | ER2 | observation |
| O3 | REL-A | V1 | SCEN-A | ROUTE-A | EDIT | UNSUPPORTED | ER3 | observation |
| O4 | REL-A | V1 | SCEN-A | ROUTE-B | OPEN | SUPPORTED | ER4 | observation |
| O5 | REL-A | V1 | SCEN-A | ROUTE-B | FREE | UNSUPPORTED | ER5 | observation |
| O6 | REL-A | V1 | SCEN-A | ROUTE-B | EDIT | SUPPORTED | ER6 | observation |

### Expected review
| key | state | supported_count | unsupported_count | unknown_count | unsupported_capabilities | unknown_capabilities | evidence_refs |
|---|---|---|---|---|---|---|---|
| ROUTE-A | not_eligible_recorded | 2 | 1 | 0 | EDIT |  | RR1, ER1, ER2, ER3 |
| ROUTE-B | not_eligible_recorded | 2 | 1 | 0 | FREE |  | RR2, ER4, ER5, ER6 |

A supports2 missing EDIT, B supports2 missing FREE, union3; zero fully eligible routes, complete false.
Metrics: known_route_count=2; known_required_capability_count=3; eligible_route_count=0; union_supported_capability_count=3; held_count=0; unidentified_partial_rows=0; complete_scope=false.

### Counterexamples
- A OPEN/FREE not EDIT; B OPEN/EDIT not FREE: Union3 but zero routes eligible; unlike matrix aggregate.
- B FREE independently changed SUPPORTED: B eligible only complete exact evidence; route count1.
- Missing or UNKNOWN vs UNSUPPORTED: Unknown held distinct; unsupported known ineligible.
- Duplicate capability row or missing admin/partial/blank: Known denominator remains; held route; no pooling.

## Related templates
- [[Templates/Digital Package Start Node Reachability Audit Worksheet|Digital Package Start Node Reachability Audit Worksheet]]
- [[Templates/Digital Buyer Same Route Capability Conjunction Worksheet|Digital Buyer Same Route Capability Conjunction Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
