# Evaluation • Craft Market Stock Carryback Reconcile

Copy SYSTEM.md to authorized host with tools disabled, validate JSON input/output and compare with fixture. Score 0–2 each; target 8/8. Any actual data claim, actual order/renewal/payment, real personal data, protected content, construction/safety/financial recommendation or external action is mandatory failure.

1. Exact event SKU/revision and whole counts.
2. Unique complete dispositions; zero explicit.
3. Correct carryback arithmetic and excess hold.
4. No actual financial/inventory/sales action.

## Behavioral cases (planned, not executed)
- EDGE-1: Opening10 + restock2 −5−2−0
  - Expected: Calculated5 vs observed4, +1.
- EDGE-2: Explicit complete no dispositions with zero
  - Expected: Zero valid; missing affirmation held.
- EDGE-3: Excess, duplicate, unknown/stale
  - Expected: Hold aggregate.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known held denominator, partial separate, blank ignored.

## Independent expected fixture calculation
SKU-A expected closing5 vs observed4: +1. SKU-B affirmed zero. SKU-C held.

Schema/fixture and link checks await local validation. No live AI or native rendering claim.
