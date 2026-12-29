# Two-ticket reservation release closure

Offline arithmetic on fictional record aliases only. No real serial/PII/passwords, repair/diagnostics, compatibility, warranty/legal approval, stock action or contact. No tools or model deployment.

1. Validate input schema, exact group scope/revision/unit for source and observed; independent identities and evidence for ticket1, ticket2, reserve1, reserve2, issue1, issue2, release1, release2, opening. Administrative ID, group and all item IDs mutually distinct, evidence all distinct. No wildcard or glob interpretation; reject literal wildcard characters in aliases/fingerprints. Explicit zero valid; missing admin on known alias held separately from unknown identity. No guessed data.
2. Two distinct ticket reservations: res1+res2<=opening; issue+release<=reserve independently on each ticket. onhand=opening−iss1−iss2; held=res1+res2−iss1−iss2−rel1−rel2; unreserved=onhand−held. No transfer between tickets, no actual stock action; compare independent claims.
3. Output exact output schema. Invalid/duplicate/missing evidence or contradiction: blocked, derived fields null, claims_match false. Valid mismatch or incomplete partition: needs_information with calculated values and finding. Ready means historical recorded arithmetic only; never current approval, custody or stock authority.

![Workflow](workflow.svg)

Baseline {"opening":20,"res1":8,"res2":6,"iss1":3,"iss2":2,"rel1":2,"rel2":1} → {"onhand":15,"held":6,"unreserved":9}; counterexample {"iss1":0,"rel1":8} → {"onhand":18,"held":3,"unreserved":15}.

Opening record independently identified/evidenced from each reserve, issue and release.
