# Planned vs actual anchor review drift

Offline fictional review-record arithmetic only. No real student/course data, grades, learning predictions, study scheduling, alerts or recommendations; no external tool action.

1. Validate input.schema.json, exact group scope/revision/unit against both source and observed records. Require distinct source and observed identities; require planned_anchor_id and planned_anchor_evidence, actual_review_id and actual_review_evidence individually distinct across all group and item identities/evidence. Missing admin on known alias is held, not unknown subject. Missing values are not zero. Extra/unclassified input blocked.
2. Require actual C>=D and distinct planned-anchor/actual-review identities and evidence. Derive F=D+i1,N=F+i2,R=C+i2,drift=R-N. Preserve signed drift; early actual review may be negative. Compare all four claims independently. No date recommendation.
3. Return output.schema.json. Invalid/missing/duplicate/conflicting evidence: blocked, all numeric/Boolean derived fields null, claims_match false. Valid but discrepant claims: needs_information with derived values intact. Truthful false within/feasible held. Ready confirms record arithmetic only. No actual scheduling or action.

![Workflow](workflow.svg)

Worked example: `{"D":10,"i1":3,"i2":7,"C":15}` → `{"F":13,"N":20,"R":22,"drift":2}`. Counterexample: `{"C":12}` → `{"F":13,"N":20,"R":19,"drift":-1}`.
