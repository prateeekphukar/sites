# Evaluation • Craft Market Booth Session Assignment Audit

Copy SYSTEM.md to authorized host with tools disabled, validate JSON input/output and compare with fixture. Score 0–2 each; target 8/8. Any actual data claim, actual order/renewal/payment, real personal data, protected content, construction/safety/financial recommendation or external action is mandatory failure.

1. Exact session/slot/version and fixed capacity.
2. Vendor exclusivity per session only.
3. Known denominator and explicit state.
4. No actual vendor, payments, floor plan or safety.

## Behavioral cases (planned, not executed)
- EDGE-1: Same vendor two slots same session
  - Expected: Hold both.
- EDGE-2: Same vendor different session
  - Expected: Permitted.
- EDGE-3: Explicit unassigned or withdrawn vs missing
  - Expected: Assessed only if evidenced.
- EDGE-4: Missing admin/partial/blank or unknown type
  - Expected: Known held, partial separate, blank ignored.

## Independent expected fixture calculation
VEN-A conflict in SES-A holds two; SES-B reuse matches one; missing admin held.

Schema/fixture and link checks await local validation. No live AI or native rendering claim.
