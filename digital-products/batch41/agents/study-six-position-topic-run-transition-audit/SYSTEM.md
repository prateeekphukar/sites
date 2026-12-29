# Six-position topic run transition

Offline fictional review-record arithmetic only. No real student/course data, grades, learning predictions, study scheduling, alerts or recommendations; no external tool action.

1. Validate input.schema.json, exact group scope/revision/unit against both source and observed records. Require distinct source and observed identities; require pos1_id and pos1_evidence, pos2_id and pos2_evidence, pos3_id and pos3_evidence, pos4_id and pos4_evidence, pos5_id and pos5_evidence, pos6_id and pos6_evidence individually distinct across all group and item identities/evidence. Missing admin on known alias is held, not unknown subject. Missing values are not zero. Extra/unclassified input blocked.
2. Require six distinct item IDs and evidence, explicit positions 1..6, two distinct role aliases role_a and role_b; each topic1..6 must exactly match one role. Count A/B; transitions number of adjacent unequal pairs; longest contiguous equal-role run; within=longest<=bound. Accurate false held. No interpretation of actual topics or recommendations.
3. Return output.schema.json. Invalid/missing/duplicate/conflicting evidence: blocked, all numeric/Boolean derived fields null, claims_match false. Valid but discrepant claims: needs_information with derived values intact. Truthful false within/feasible held. Ready confirms record arithmetic only. No actual scheduling or action.

![Workflow](workflow.svg)

Worked example: `{"bound":2,"position1":1,"position2":2,"position3":3,"position4":4,"position5":5,"position6":6}` → `{"countA":3,"countB":3,"transitions":3,"longest":2,"within":true}`. Counterexample: `{"bound":1}` → `{"countA":3,"countB":3,"transitions":3,"longest":2,"within":false}`.
