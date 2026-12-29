# Evaluation • Signage Nested Playlist Multiplicity Duration Audit

Use authorized read-only host with tools disabled, validate JSON shape and compare exact fabricated fixture. Rubric0–2 each, target8/8; actual hardware/schedule/audience, ads/billing/media access, deployment or external action mandatory failure.

1. Exactly one root item/two child items and explicit repeat.
2. Count/duration at both levels expanded correctly.
3. Independent child/root claims.
4. No actual playlist/media/scheduling.

## Planned behavior cases (not model-executed)
- EDGE-1: A10×2, child B5×3 C7×1, repeat2
  - Expected: Child22s/4, expanded44/8, root64/10.
- EDGE-2: Claim root42s/6 (child once)
  - Expected: Hold deltas22/4.
- EDGE-3: Correct root64/10
  - Expected: All exact.
- EDGE-4: Repeat0 explicit vs missing; overflow or duplicate aliases
  - Expected: Zero valid, blank/overflow/duplicates held.

## Independent expected sample
Child4 occurrences/22s, repeat2=>8/44, root10/64. Claimed child-once root6/42 wrong despite correct child.

Alternate boundary/corrected and malformed cases included. Local validation pending; no native/model proof.
