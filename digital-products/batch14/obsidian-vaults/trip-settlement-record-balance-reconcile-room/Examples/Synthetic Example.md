---
kit_id: "trip-settlement-record-balance-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Declared currency USD, figures in user-supplied integer minor units; opening June 1 2027 10:00Z; cutoff June 3 18:00Z.

| Alias | Approved signed opening net | Ref |
|---|---:|---|
| P-A | 500 | OPEN-A |
| P-B | -400 | OPEN-B |
| P-C | -100 | OPEN-C |

Opening sum 500−400−100=0. All rows below recorded June 2 10:00Z in declared currency.

| Transfer | Payer | Payee | Amount | Ref |
|---|---|---|---:|---|
| T1 | P-B | P-A | 300 | REF-T1 |
| T2 | P-C | P-A | 100 | REF-T2 |
| T3 | P-B | P-B | 50 | REF-T3 |
| T4 | P-X | P-A | 20 | REF-T4 |

Expected valid T1/T2: apply +300 to B/−300 to A, +100 C/−100 A; T3 self and T4 unknown alias held. Resulting P-A +100, P-B −100, P-C 0; sum zero. **2 applied recorded transfers, 2 held; only partial verified ledger.** If opening nets don't sum to zero, all held and no resulting balances. No suggestion or execution of any payment or financial advice.

## Related templates
- [[Templates/Approved Opening Net Register|Approved Opening Net Register]]
- [[Templates/Recorded Transfer Evidence|Recorded Transfer Evidence]]
- [[Templates/Transfer Reconciliation Exceptions|Transfer Reconciliation Exceptions]]
- [[Templates/Recorded Balance Review|Recorded Balance Review]]
- [[Home]]
