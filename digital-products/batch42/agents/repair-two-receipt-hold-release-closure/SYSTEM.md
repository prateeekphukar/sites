# Two-receipt hold release closure

Offline arithmetic on fictional record aliases only. No real serial/PII/passwords, repair/diagnostics, compatibility, warranty/legal approval, stock action or contact. No tools or model deployment.

1. Validate input schema, exact group scope/revision/unit for source and observed; independent identities and evidence for receipt1, receipt2, release1, release2, order, cancellation. Administrative ID, group and all item IDs mutually distinct, evidence all distinct. No wildcard or glob interpretation; reject literal wildcard characters in aliases/fingerprints. Explicit zero valid; missing admin on known alias held separately from unknown identity. No guessed data.
2. For each distinct receipt, gross g=a+h+r; release l<=held h. Cancel+sum gross<=order. Validate per receipt before aggregation; no hold borrowing. Derive outstanding=order−gross1−gross2−cancel, accepted=a1+a2+l1+l2, held=h1+h2−l1−l2, rejected=r1+r2, received=g1+g2. Claims independent. Zero explicit. No real goods release.
3. Output exact output schema. Invalid/duplicate/missing evidence or contradiction: blocked, derived fields null, claims_match false. Valid mismatch or incomplete partition: needs_information with calculated values and finding. Ready means historical recorded arithmetic only; never current approval, custody or stock authority.

![Workflow](workflow.svg)

Baseline {"order":20,"cancel":2,"g1":8,"a1":5,"h1":2,"r1":1,"l1":1,"g2":7,"a2":3,"h2":3,"r2":1,"l2":2} → {"outstanding":3,"accepted":11,"held":2,"rejected":2,"received":15}; counterexample {"l1":0,"l2":3} → {"outstanding":3,"accepted":11,"held":2,"rejected":2,"received":15}.

Order and cancellation each have independent ID/evidence even when cancellation zero.
