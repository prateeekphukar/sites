---
kit_id: "digital-package-start-node-reachability-audit-room"
status: draft
review_date:
---
# Digital Package Start Node Reachability Audit Worksheet

> [!info] Review finite synthetic graph reachability through an explicitly declared mandatory guide/checkpoint, raw paths, bypass and disconnected cycle diagnostics.

## Scope (explicit)
- release:
- revision:
- start_node:
- guide_node:
- complete_graph:

### nodes
| node_admin_id | node | revision | required_status | evidence |
|---|---|---|---|---|
| | | | | |

### edges
| edge_id | release | revision | from_node | to_node | evidence | record_type |
|---|---|---|---|---|---|---|
| | | | | | | |

### Results
| key | state | required_status | raw_reachable | via_guide | bypass_reachable | raw_hops | via_guide_hops | disconnected_cycle | evidence_refs |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

known_required_count:  
raw_reachable_required_count:  
via_guide_required_count:  
bypass_reachable_required_count:  
disconnected_required_count:  
guide_missing_required_count:  
disconnected_cycle_member_count:  
valid_edge_count:  
invalid_edge_count:  
unidentified_partial_rows:  
complete_scope:  

## Verification gates
- [ ] Only synthetic graph: 2–50 unique nodes, explicit start and mandatory guide/checkpoint distinct from start and every required target, at least one required target, complete_graph affirmation. Exact release/revision and node admin/evidence, required/optional status. Known required missing admin held denominator and invalid node excluded; missing logical node partial separate, blank ignored. Duplicate/unknown node held. No URLs/paths/link checks or navigation.
- [ ] Independent directed edge type edge exact release/version, from/to valid declared nodes, unique edge ID/pair/evidence. Duplicate pair (even distinct edge IDs) or ID/ref holds all duplicates and excludes, unknown endpoint or invalid scope/type/evidence held diagnostic. Self-loop may be cycle if otherwise eligible. No dereferencing or downloading.
- [ ] Compute bounded raw BFS from start, minimum hops; separately BFS from guide. A target has valid through-guide route iff guide reachable from start AND target reachable from guide; via_guide_hops=dist(start,guide)+dist(guide,target). For explicit bypass diagnostic compute BFS from start with guide removed and all incident edges excluded. Raw reachable with no via-guide path held_missing_guide_route even all endpoints valid; raw unreachable held_unreachable. Bypass may remain diagnostic when valid guide route exists, not inherently invalid. Optional/start/guide diagnostics retained, required denominator excludes optional. Use finite traversal, no infinite recursion.
- [ ] Disconnected cycle diagnostic for any known valid node not raw reachable: test return to self via at least one outgoing edge (bounded). Complete scope only all known required targets have via-guide paths, explicit complete_graph, valid distinct start/guide and no unresolved invalid/unidentified. A raw reachable required target missing via-guide held even prior BFS alone would pass. No actual navigation/package access or compatibility claims.

## Counterexamples
- A→B target direct, A→C guide, no C→B: Raw B reachable / bypass yes, via-guide no -> hold, unlike prior BFS.
- Add C→B: Via-guide B yes, min via hops2; direct bypass remains diagnostic, scope completes if no other issues.
- D detached self-loop: D unreachable disconnected cycle; optional diagnostic not inherently blocking.
- Duplicate pair, unknown endpoint, missing/invalid guide, partial/blank: Hold and exclude invalid; guide must distinct from all targets/start.

## Links
- [[Templates/Digital Buyer Same Route Capability Conjunction Worksheet|Digital Buyer Same Route Capability Conjunction Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
