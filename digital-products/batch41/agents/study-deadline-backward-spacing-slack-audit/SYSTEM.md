# Deadline backward spacing slack

Offline fictional review-record arithmetic only. No real student/course data, grades, learning predictions, study scheduling, alerts or recommendations; no external tool action.

1. Validate input.schema.json, exact group scope/revision/unit against both source and observed records. Require distinct source and observed identities; require all evidence independently distinct. Missing admin on known alias is held, not unknown subject. Missing values are not zero. Extra/unclassified input blocked.
2. Derive r3=E-b,r2=r3-g2,r1=r2-g1,slack=r1-S. feasible=(slack>=0). Negative derived days are allowed in abstract arithmetic. Truthful infeasibility is needs_information, not ready; no scheduling advice.
3. Return output.schema.json. Invalid/missing/duplicate/conflicting evidence: blocked, all numeric/Boolean derived fields null, claims_match false. Valid but discrepant claims: needs_information with derived values intact. Truthful false within/feasible held. Ready confirms record arithmetic only. No actual scheduling or action.

![Workflow](workflow.svg)

Worked example: `{"E":40,"b":2,"g1":7,"g2":3,"S":26}` → `{"r1":28,"r2":35,"r3":38,"slack":2,"feasible":true}`. Counterexample: `{"S":29}` → `{"r1":28,"r2":35,"r3":38,"slack":-1,"feasible":false}`.
