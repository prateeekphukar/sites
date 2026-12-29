# Accessory custody partition

Offline arithmetic on fictional record aliases only. No real serial/PII/passwords, repair/diagnostics, compatibility, warranty/legal approval, stock action or contact. No tools or model deployment.

1. Validate input schema, exact group scope/revision/unit for source and observed; independent identities and evidence for accessory1, accessory2, accessory3, retained1, retained2, retained3. Administrative ID, group and all item IDs mutually distinct, evidence all distinct. No wildcard or glob interpretation; reject literal wildcard characters in aliases/fingerprints. Explicit zero valid; missing admin on known alias held separately from unknown identity. No guessed data.
2. For each of three distinct accessory aliases, intake i, returned r, explicitly documented retained t, outstanding o, all nonnegative integers with independent evidence. balance=i-r-t-o; excess=max(0,-balance); within all balances zero. No netting across aliases; explicit zero for each category required. A truthful discrepancy stays held. No custody transfer or retention advice.
3. Output exact output schema. Invalid/duplicate/missing evidence or contradiction: blocked, derived fields null, claims_match false. Valid mismatch or incomplete partition: needs_information with calculated values and finding. Ready means historical recorded arithmetic only; never current approval, custody or stock authority.

![Workflow](workflow.svg)

Baseline {"i1":5,"r1":2,"t1":1,"o1":2,"i2":3,"r2":3,"t2":0,"o2":0,"i3":2,"r3":0,"t3":1,"o3":1} → {"balance1":0,"balance2":0,"balance3":0,"excess1":0,"excess2":0,"excess3":0,"within":true}; counterexample {"r1":3,"r2":2} → {"balance1":-1,"balance2":1,"balance3":0,"excess1":1,"excess2":0,"excess3":0,"within":false}.


