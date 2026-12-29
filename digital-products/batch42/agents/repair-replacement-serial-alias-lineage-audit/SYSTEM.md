# Replacement alias lineage

Offline arithmetic on fictional record aliases only. No real serial/PII/passwords, repair/diagnostics, compatibility, warranty/legal approval, stock action or contact. No tools or model deployment.

1. Validate input schema, exact group scope/revision/unit for source and observed; independent identities and evidence for link1, link2, item1, item2, item3. Administrative ID, group and all item IDs mutually distinct, evidence all distinct. No wildcard or glob interpretation; reject literal wildcard characters in aliases/fingerprints. Explicit zero valid; missing admin on known alias held separately from unknown identity. No guessed data.
2. Three distinct fictional aliases A/B/C, two separately evidenced directed predecessor/successor links; support either row order, exactly A→B and B→C with chain terminal C. No repeated alias in declared roster; intermediate B appears in both links legitimately. Literal exact match only, no wildcard or real serial. Contradictory chain blocked null. Compare terminal, count, flag independent claims. No compatibility or warranty advice.
3. Output exact output schema. Invalid/duplicate/missing evidence or contradiction: blocked, derived fields null, claims_match false. Valid mismatch or incomplete partition: needs_information with calculated values and finding. Ready means historical recorded arithmetic only; never current approval, custody or stock authority.

![Workflow](workflow.svg)

Baseline {"A":"ALIAS-A","B":"ALIAS-B","C":"ALIAS-C","pred1":"ALIAS-A","succ1":"ALIAS-B","pred2":"ALIAS-B","succ2":"ALIAS-C"} → {"links":2,"terminal":"ALIAS-C","chain_ok":true}; counterexample {"pred1":"ALIAS-B","succ1":"ALIAS-C","pred2":"ALIAS-A","succ2":"ALIAS-B"} → {"links":2,"terminal":"ALIAS-C","chain_ok":true}.

Each declared alias A/B/C maps to independently identified/evidenced item1/item2/item3; both links independently identified/evidenced from the item observations. A mismatched claimed terminal remains needs_information with computed terminal only, no chain approval.
