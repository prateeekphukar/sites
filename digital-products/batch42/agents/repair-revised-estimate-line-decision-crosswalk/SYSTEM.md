# Revised estimate line decision crosswalk

Offline arithmetic on fictional record aliases only. No real serial/PII/passwords, repair/diagnostics, compatibility, warranty/legal approval, stock action or contact. No tools or model deployment.

1. Validate input schema, exact group scope/revision/unit for source and observed; independent identities and evidence for current1, current2, current3, prior1, prior2, prior3. Administrative ID, group and all item IDs mutually distinct, evidence all distinct. No wildcard or glob interpretation; reject literal wildcard characters in aliases/fingerprints. Explicit zero valid; missing admin on known alias held separately from unknown identity. No guessed data.
2. Current aliases and prior aliases each distinct. Three current lines use exact literal aliases and fingerprints; join to prior decision by alias, not row position. No alias match → unmatched; fingerprint differs → changed (even if prior decision accepted); same fingerprint and accepted → unchanged_accepted; same fingerprint and declined/pending → nonaccepted. All four categories mutually exclusive; compare classification for all three and counts. This is historical crosswalk only; no current approval or estimate advice. A matched prior row is not an authorization.
3. Output exact output schema. Invalid/duplicate/missing evidence or contradiction: blocked, derived fields null, claims_match false. Valid mismatch or incomplete partition: needs_information with calculated values and finding. Ready means historical recorded arithmetic only; never current approval, custody or stock authority.

![Workflow](workflow.svg)

Baseline {"c1":"L-A","c2":"L-B","c3":"L-C","cf1":"F-A","cf2":"F-B2","cf3":"F-C","p1":"L-C","p2":"L-A","p3":"L-B","pf1":"F-C","pf2":"F-A","pf3":"F-B","decision1":"pending","decision2":"accepted","decision3":"accepted"} → {"class1":"unchanged_accepted","class2":"changed","class3":"nonaccepted","unchanged":1,"changed":1,"unmatched":0,"nonaccepted":1}; counterexample {"c3":"L-D"} → {"class1":"unchanged_accepted","class2":"changed","class3":"unmatched","unchanged":1,"changed":1,"unmatched":1,"nonaccepted":0}.

Any changed, unmatched or nonaccepted current line is review-held even with accurate claims; only all unchanged accepted classifications can reconcile historically, never grant current approval.

Declared prior_version must differ from current revision; prior_recorded_version must equal prior_version, current_line_version must exactly equal revision. Prior evidence is a historical group, not current approval.
