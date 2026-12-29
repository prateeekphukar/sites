# Two-wait-reason exclusive clock

Offline arithmetic on fictional record aliases only. No real serial/PII/passwords, repair/diagnostics, compatibility, warranty/legal approval, stock action or contact. No tools or model deployment.

1. Validate input schema, exact group scope/revision/unit for source and observed; independent identities and evidence for approval_wait, parts_wait. Administrative ID, group and all item IDs mutually distinct, evidence all distinct. No wildcard or glob interpretation; reject literal wildcard characters in aliases/fingerprints. Explicit zero valid; missing admin on known alias held separately from unknown identity. No guessed data.
2. Positive horizon H, two separately evidenced half-open wait intervals [a0,a1),[p0,p1) contained within [0,H]; endpoints allowed equal for explicit zero duration. both=max(0,min(a1,p1)−max(a0,p0)); approval_only=a1−a0−both; parts_only=p1−p0−both; union=approval_only+parts_only+both; neither=H−union; partition=union+neither. Don't double-count concurrent time; no actual scheduling, estimates or diagnosis.
3. Output exact output schema. Invalid/duplicate/missing evidence or contradiction: blocked, derived fields null, claims_match false. Valid mismatch or incomplete partition: needs_information with calculated values and finding. Ready means historical recorded arithmetic only; never current approval, custody or stock authority.

![Workflow](workflow.svg)

Baseline {"H":100,"a0":10,"a1":60,"p0":40,"p1":80} → {"approval_only":30,"parts_only":20,"both":20,"neither":30,"union":70,"partition":100}; counterexample {"a0":40,"a1":40} → {"approval_only":0,"parts_only":40,"both":0,"neither":60,"union":40,"partition":100}.


