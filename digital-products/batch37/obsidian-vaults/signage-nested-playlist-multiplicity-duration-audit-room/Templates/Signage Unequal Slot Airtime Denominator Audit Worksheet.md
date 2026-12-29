---
kit_id: "signage-nested-playlist-multiplicity-duration-audit-room"
status: draft
review_date:
---
# Signage Unequal Slot Airtime Denominator Audit Worksheet

> [!info] Review synthetic variable-length slot airtime share separate from occurrence-count share.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- target:
- slots:
- claimed_target_duration:
- claimed_full_duration:
- claimed_share_bps:

## Review fields
- target_duration:
- full_duration:
- target_count:
- full_count:
- airtime_share_bps:
- count_share_bps_diagnostic:
- target_delta:
- full_delta:
- share_delta:
- claims_match:

## Verification gate
- [ ] Synthetic exact three distinct slot aliases, explicit known target alias, whole duration positive1..1e6 s and whole occurrence count0..1e6, unique evidence aliases, strict scope/revision/admin/unit. Missing not zero, duplicate/stale/invalid held; total weighted airtime must positive for ratio. No actual ads, scheduling, playback, audience or billing.
- [ ] Each slot weighted airtime=duration×count; target weighted sum for exact alias, full sum all. Airtime share floor(10000×target duration/full duration), count diagnostic floor(10000×target count/full count) when positive. Do not assume equal slot durations or use count share as airtime.
- [ ] Compare independent claimed target/full weighted duration and airtime share exact, signed deltas. Correct weighted counts with count-based share held. No actual ad exposure or billing recommendations.

## Counterexamples
- T10×2 H15×1 F5×2: Target20/full45 floor4444bps, count2/5=4000 diagnostic.
- Claim share4000: Held +444 despite exact target/full duration.
- Claim4444: Exact.
- Zero count explicit vs all counts0: Zero per slot okay; full denominator0 undefined/held.

## Links
- [[Templates/Signage Nested Playlist Multiplicity Duration Audit Worksheet|Signage Nested Playlist Multiplicity Duration Audit Worksheet]]
- [[Templates/Signage Periodic Slot Complete Play Window Audit Worksheet|Signage Periodic Slot Complete Play Window Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
