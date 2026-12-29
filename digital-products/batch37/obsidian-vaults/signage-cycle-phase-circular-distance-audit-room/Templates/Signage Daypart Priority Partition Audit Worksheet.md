---
kit_id: "signage-cycle-phase-circular-distance-audit-room"
status: draft
review_date:
---
# Signage Daypart Priority Partition Audit Worksheet

> [!info] Audit synthetic interval priority partition into baseline, two overrides and unresolved tie durations.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- length:
- baseline_alias:
- overrides:
- claimed_baseline:
- claimed_b:
- claimed_c:
- claimed_tie:
- claimed_total:

## Review fields
- baseline_duration:
- first_override_duration:
- second_override_duration:
- unresolved_tie_duration:
- partition_total:
- claim_deltas:
- claims_match:
- priority_resolved:

## Verification gate
- [ ] Synthetic baseline timeline [0,L), integer seconds L positive≤1e6 and two distinct override aliases not baseline, exact independent evidence. Each override positive interval 0≤start<end≤L, explicit integer priority0..1e6 (higher wins). Equal priorities allowed and yield unresolved tie when both active. Strict scope/revision/unit s/admin/evidence, missing not zero, invalid/duplicate held. No actual daypart scheduling or playback/ads.
- [ ] Sort breakpoints 0,L and both starts/ends; each adjacent segment classify active overrides. None -> baseline; one -> that override; both -> higher supplied priority, equal -> unresolved tie, never break via order. Sum segment durations per category, total equals L, no double count.
- [ ] Compare baseline, first, second, tie and total independent claims exact. Claims match distinct from priority resolved (tie duration zero). Equal-priority active overlap held even if all numeric claims exact. No live schedule or engine behavior.

## Counterexamples
- L120 B20..80 p2 C50..100 p1: A40 B60 C20 tie0.
- Equal p1/p1 with exact claims40/30/20/30: Claims match but tie30 unresolved, held.
- Touching overrides: No simultaneous segment, tie0.
- Outside or reversed interval/duplicate alias: Held, no clipping or implicit priority.

## Links
- [[Templates/Signage Cycle Phase Circular Distance Audit Worksheet|Signage Cycle Phase Circular Distance Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
