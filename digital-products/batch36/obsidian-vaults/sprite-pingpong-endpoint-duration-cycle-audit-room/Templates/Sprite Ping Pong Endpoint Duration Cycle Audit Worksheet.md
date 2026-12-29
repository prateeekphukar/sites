---
kit_id: "sprite-pingpong-endpoint-duration-cycle-audit-room"
status: draft
review_date:
---
# Sprite Ping Pong Endpoint Duration Cycle Audit Worksheet

> [!info] Check synthetic three-frame endpoint-exclusive ping-pong cycle order and duration arithmetic.

## Explicit synthetic inputs
- scope_alias:
- revision:
- unit:
- admin_id:
- evidence:
- frames:
- claimed_order:
- claimed_count:
- claimed_duration:

## Review fields
- expected_order:
- expected_count:
- expected_duration:
- order_matches:
- count_delta:
- duration_delta:
- claims_match:

## Verification gate
- [ ] Synthetic animation frame aliases only, exactly three distinct in declared sequence A/B/C (opaque aliases), explicit whole positive duration ms1..1e6 each in this bounded profile, separate unique evidence aliases, explicit scope/revision/admin/evidence/unit ms. Independently claimed order array bounded 0..12, count0..12 and total duration0..12e6; zero claim valid mismatch, missing not zero. No actual sprites/media, audio, engine activation, game behavior promise.
- [ ] Endpoint-once repeating ping-pong convention for exactly three frames: sequence frame0, frame1, frame2, frame1, then next cycle begins frame0. Endpoint frames included once per cycle, interior frame twice. Count 4, duration dA+dB+dC+dB. No duplicate endpoint pauses or including next cycle's first frame.
- [ ] Compare independent claimed order exact element-by-element, length, count and total duration (calculated−claimed). Same total with wrong order held. Not actual runtime playback, loop timing or engine guarantees.

## Counterexamples
- 80/120/150ms A/B/C: ABCB, 4 entries, 470ms.
- Claim ABCCBA, 6 entries,700ms: Order mismatch, count−2, duration−230; held.
- Correct ABCB 4 470: All match.
- Duplicate frame/evidence or absent duration claim: Hold, no inferred timing.

## Links
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
