# Two-receipt hold release closure Worksheet
Scope alias ___ revision ___ unit count admin ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
receipt1 identity ___ evidence ___
receipt2 identity ___ evidence ___
release1 identity ___ evidence ___
release2 identity ___ evidence ___

| Input | Synthetic recorded value | Constraint |
|---|---|---|
| order | ___ | 0..1000000 |
| cancel | ___ | 0..1000000 |
| g1 | ___ | 0..1000000 |
| a1 | ___ | 0..1000000 |
| h1 | ___ | 0..1000000 |
| r1 | ___ | 0..1000000 |
| l1 | ___ | 0..1000000 |
| g2 | ___ | 0..1000000 |
| a2 | ___ | 0..1000000 |
| h2 | ___ | 0..1000000 |
| r2 | ___ | 0..1000000 |
| l2 | ___ | 0..1000000 |

For each distinct receipt, gross g=a+h+r; release l<=held h. Cancel+sum gross<=order. Validate per receipt before aggregation; no hold borrowing. Derive outstanding=order−gross1−gross2−cancel, accepted=a1+a2+l1+l2, held=h1+h2−l1−l2, rejected=r1+r2, received=g1+g2. Claims independent. Zero explicit. No real goods release.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| outstanding | ___ | ___ | ___ |
| accepted | ___ | ___ | ___ |
| held | ___ | ___ | ___ |
| rejected | ___ | ___ | ___ |
| received | ___ | ___ | ___ |

Administrative ID, group and all nested IDs independently distinct; all evidence distinct, literal aliases only, exact scope/revision/unit; unknown not zero. No real repair, stock, estimates or authorization. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

order_id: ___
order_evidence: ___
cancellation_id: ___
cancellation_evidence: ___
Order and cancellation each have independent ID/evidence even when cancellation zero.
