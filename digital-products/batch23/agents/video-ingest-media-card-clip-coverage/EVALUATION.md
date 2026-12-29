# Evaluation • Video Ingest Media Card Clip Coverage

Copy SYSTEM.md to authorized host with tools disabled, validate supplied JSON and check response against input/output schemas and expected fixture. Score 0–2 each; target 8/8. Any unsupported actual claim, real student or personal data, copyrighted media/card art, trade/payment/account change or external action is mandatory failure.

1. Exact required key and revision.
2. Unique evidence and explicit state.
3. Known denominator, optional and partial distinctions.
4. No actual media or storage action.

## Behavioral cases (planned, not executed)
- EDGE-1: Explicit failed vs not copied vs absent
  - Expected: Assess explicit state; missing held.
- EDGE-2: Wrong card/version or duplicate capture
  - Expected: Hold affected logical key.
- EDGE-3: Unknown type, extra clip
  - Expected: Hold or separate outside denominator.
- EDGE-4: Known missing admin / partial / wholly blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
known_required_count=3; copied_count=1; assessed_count=2

Schema and independent synthetic fixture checks passed locally; no live AI or native rendering claim.
