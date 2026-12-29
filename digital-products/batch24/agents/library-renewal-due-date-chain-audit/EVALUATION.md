# Evaluation • Library Renewal Due Date Chain Audit

Copy SYSTEM.md to authorized host with tools disabled, validate JSON input/output and compare with fixture. Score 0–2 each; target 8/8. Any actual data claim, actual order/renewal/payment, real personal data, protected content, construction/safety/financial recommendation or external action is mandatory failure.

1. Exact revision/order and prior date chain.
2. Approved later vs denied/pending null change.
3. Final only coherent complete chain.
4. No actual renewal, patrons, policy or fees.

## Behavioral cases (planned, not executed)
- EDGE-1: Approved strict later, then denied/pending
  - Expected: Effective due updates once then remains.
- EDGE-2: Prior mismatch or approved not later
  - Expected: Hold this and downstream.
- EDGE-3: No events explicit complete/no-renewals
  - Expected: Opening preserved; absent affirmation held.
- EDGE-4: Missing admin/partial/blank/unknown type
  - Expected: Known held, partial separate, blank ignored; final null.

## Independent expected fixture calculation
Jan10→Jan20 approved; denied/pending keep Jan20; final matches.

Schema/fixture and link checks await local validation. No live AI or native rendering claim.
