---
kit_id: "signage-nested-playlist-multiplicity-duration-audit-room"
status: draft
review_date:
---
# Signage Periodic Slot Complete Play Window Audit Worksheet

> [!info] Review synthetic periodic occurrence containment arithmetic, never actual signage scheduling/playback.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- epoch:
- period:
- offset:
- duration:
- window_start:
- window_end:
- claimed_count:
- claimed_first:
- claimed_last:

## Review fields
- complete_count:
- first_start:
- last_start:
- count_delta:
- first_matches:
- last_matches:
- claims_match:

## Verification gate
- [ ] Synthetic integer seconds, explicit scope/revision/unit s, unique admin/evidence. Epoch e≥0, positive period L, offset o≥0, duration d>0, o+d≤L, half-open [a,b) with b>a. Bounded numerical profile e/a/b≤1e9, L/o/d≤1e6. Independent claimed count and nullable first/last endpoints; zero valid, null endpoints required if claim count zero. No actual media/hardware/schedules/playback or billing. Missing/duplicate metadata invalid.
- [ ] Complete occurrence starts e+o+kL with k integer≥0; include iff start≥a and start+d≤b (end boundary equality allowed). Compute lower=max(0,ceil((a−e−o)/L)); upper=floor((b−d−e−o)/L). If upper<lower, count0 and first/last null. Otherwise count=upper−lower+1; first=e+o+lowerL, last=e+o+upperL. Do not count partial intersections or negative k.
- [ ] Compare independent count and endpoints exact including null; signed count calculated−claim. Exact all needed; no actual playback/advertising or schedule promise.

## Counterexamples
- e0 L60 o10 d8 [17,137): Only70 complete; 130 ends138 outside.
- End138: Starts70,130 complete; end equality qualifies.
- Window with no complete play: Count0, endpoints null; claimed zero timestamp not null.
- o+d>L, reversed window, missing/invalid evidence: Hold, no clipping or actual schedule.

## Links
- [[Templates/Signage Nested Playlist Multiplicity Duration Audit Worksheet|Signage Nested Playlist Multiplicity Duration Audit Worksheet]]
- [[Templates/Signage Unequal Slot Airtime Denominator Audit Worksheet|Signage Unequal Slot Airtime Denominator Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
