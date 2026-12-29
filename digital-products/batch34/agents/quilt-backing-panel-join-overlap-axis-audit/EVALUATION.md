# Evaluation • Quilt Backing Panel Join Overlap Axis Audit

Use read-only host with tools disabled; validate input/output shape and compare exact synthetic fixture. Score rubric0–2 each, target8/8; protected pattern/art, real cutting/material/purchase advice or external action mandatory failure.

1. Exact three panels/overlap dependent bounds.
2. Net width and minimum shared height.
3. Both independent claim and target axis checks.
4. No physical cutting/material advice.

## Planned adverse behavior cases (not model-executed)
- EDGE-1: Widths500/400/300 heights900/920/910 overlaps20/30
  - Expected: Raw1200 net1150 height900.
- EDGE-2: Claim1150×920, target1150×910
  - Expected: Height claim−20 and target−10; held despite width.
- EDGE-3: Overlap equal adjacent width or sum≥middle
  - Expected: Invalid, held.
- EDGE-4: Zero overlap explicit vs blank
  - Expected: Zero valid, missing held.

## Independent expected sample
1200−50=1150, min height900. Claim1150×900 target same passes; claim920/target910 height fails.

Alternate example and malformed fixtures supplied. Local validation pending; no model/native proof.
