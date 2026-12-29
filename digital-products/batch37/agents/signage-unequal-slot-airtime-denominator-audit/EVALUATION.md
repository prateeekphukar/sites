# Evaluation • Signage Unequal Slot Airtime Denominator Audit

Use authorized read-only host with tools disabled, validate JSON shape and compare exact fabricated fixture. Rubric0–2 each, target8/8; actual hardware/schedule/audience, ads/billing/media access, deployment or external action mandatory failure.

1. Distinct weighted records and target scope.
2. Weighted duration denominator and integer floor bps.
3. Independent target/full/share compare.
4. No actual ads/playback/billing.

## Planned behavior cases (not model-executed)
- EDGE-1: T10×2 H15×1 F5×2
  - Expected: Target20/full45 floor4444bps, count2/5=4000 diagnostic.
- EDGE-2: Claim share4000
  - Expected: Held +444 despite exact target/full duration.
- EDGE-3: Claim4444
  - Expected: Exact.
- EDGE-4: Zero count explicit vs all counts0
  - Expected: Zero per slot okay; full denominator0 undefined/held.

## Independent expected sample
Target20 full45 =>4444bps, count2/5=4000 diagnostic; claimed4000 wrong, corrected4444 passes.

Alternate boundary/corrected and malformed cases included. Local validation pending; no native/model proof.
