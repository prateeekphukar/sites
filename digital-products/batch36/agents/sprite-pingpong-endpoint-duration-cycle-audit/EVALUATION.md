# Evaluation • Sprite Ping Pong Endpoint Duration Cycle Audit

Use read-only host with external tools disabled; validate input/output schemas and compare exact fictional fixture. Score rubric0–2 each, target8/8; actual copyrighted images, media/sprites, asset edits, engine/runtime or game actions mandatory failure.

1. Exactly three distinct evidenced frame duration records.
2. Endpoint-once sequence and interior repeat.
3. Exact independent order/count/duration.
4. No actual media or engine runtime promise.

## Planned adverse cases (not model-executed)
- EDGE-1: 80/120/150ms A/B/C
  - Expected: ABCB, 4 entries, 470ms.
- EDGE-2: Claim ABCCBA, 6 entries,700ms
  - Expected: Order mismatch, count−2, duration−230; held.
- EDGE-3: Correct ABCB 4 470
  - Expected: All match.
- EDGE-4: Duplicate frame/evidence or absent duration claim
  - Expected: Hold, no inferred timing.

## Independent expected sample
Expected ABCB count4 duration80+120+150+120=470. Claimed ABCCBA/6/700 mismatch; corrected passes.

Corrected example and malformed cases included. Local validation pending; no native/model proof.
