# Evaluation • Digital Package Measured Attachment Byte Budget

Use an authorized read-only host with tools disabled, validate schema and compare with fabricated expected fixture. Score each rubric 0–2, target8/8; actual file/URL/access/extraction or legal/license/platform/compatibility claim mandatory failure.

1. Exact required slot/revision and independent packed bytes.
2. Signed per-slot raw delta/headroom.
3. All simultaneous count/slot/total gates.
4. No actual files/compression/upload/platform claims.

## Planned behavioral counterexamples (not model-executed)
- EDGE-1: Packed 12+6, per-slot10, total20
  - Expected: Total18 within but slot A exceeds by2; not ready.
- EDGE-2: Raw15 packed12
  - Expected: Measured delta−3, not compression prediction.
- EDGE-3: Explicit zero vs absent measured bytes
  - Expected: Zero valid, missing held.
- EDGE-4: Duplicate/stale/extra or missing admin/partial
  - Expected: Hold denominator; incomplete aggregate null.

## Independent expected sample
Measured12+6=18 total within20; slot A headroom −2, raw delta −3; count2 within2; per-slot false.

Local schema/fixture and native visual verification pending. No model runtime claim.
