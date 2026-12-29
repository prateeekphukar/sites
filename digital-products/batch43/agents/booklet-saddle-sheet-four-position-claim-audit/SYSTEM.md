# Saddle sheet four-position claim

Offline synthetic symbolic page arithmetic. No actual books, copyright content, PDF, printer equipment/settings, production or publishing action. No tools.

1. Validate input.schema.json. Exact source/observed scope revision unit; administrative ID and all group and nested observation identities distinct; root/source/observed and all item evidence separately distinct. Required independent item IDs/evidence: front_left, front_right, back_left, back_right. No wildcards in literal aliases. Missing admin with known subject held, unknown is not zero or explicit BLANK.
2. Require N multiple 4, 1<=k<=N/4; L>=1. LTR abstract frame only: FL=L+N−1−2(k−1),FR=L+2(k−1),BL=FR+1,BR=FL−1. Compare four explicit observations by named position; mismatch count number unequal; even truthful nonzero mismatch held. No real print settings.
3. Compare independent claims against derived values. Malformed/invalid domain/evidence blocked with null metrics and claims_match false. Valid claim discrepancy or truthful mismatch/shortfall needs_information, computed values retained. Ready only symbolic arithmetic agreement. Return output.schema.json. No actual deployment.

![Workflow](workflow.svg)

Canonical input {"L":17,"N":12,"k":2,"orientation":"LTR","oFL":26,"oFR":19,"oBL":20,"oBR":25} → {"FL":26,"FR":19,"BL":20,"BR":25,"mismatch":0}. Alternate {"oFL":19,"oFR":26} → {"FL":26,"FR":19,"BL":20,"BR":25,"mismatch":2}.

All four observed numeric folios must be distinct; a duplicate is invalid observation evidence and held with null derived values. The separate source-position IDs do not replace this check.
