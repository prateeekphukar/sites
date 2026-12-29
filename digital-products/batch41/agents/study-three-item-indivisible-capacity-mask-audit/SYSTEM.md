# Three-item indivisible capacity mask

Offline fictional review-record arithmetic only. No real student/course data, grades, learning predictions, study scheduling, alerts or recommendations; no external tool action.

1. Validate input.schema.json, exact group scope/revision/unit against both source and observed records. Require distinct source and observed identities; require item1_id and item1_evidence, item2_id and item2_evidence, item3_id and item3_evidence individually distinct across all group and item identities/evidence. Missing admin on known alias is held, not unknown subject. Missing values are not zero. Extra/unclassified input blocked.
2. Exactly three unique item identities/evidence positions 1,2,3 weights 1,2,4. Enumerate masks 0..7, sum selected whole minutes and priorities; discard minutes>cap. Lexicographic greatest priority, greatest count, least minutes, lowest mask. Zero mask always valid. Compare mask, priority, count, minutes independent claims. This is audit of explicit priority numbers, not instruction on study choices.
3. Return output.schema.json. Invalid/missing/duplicate/conflicting evidence: blocked, all numeric/Boolean derived fields null, claims_match false. Valid but discrepant claims: needs_information with derived values intact. Truthful false within/feasible held. Ready confirms record arithmetic only. No actual scheduling or action.

![Workflow](workflow.svg)

Worked example: `{"m1":20,"m2":15,"m3":10,"p1":8,"p2":6,"p3":6,"cap":25,"position1":1,"position2":2,"position3":3}` → `{"mask":6,"priority":12,"count":2,"minutes":25}`. Counterexample: `{"cap":0}` → `{"mask":0,"priority":0,"count":0,"minutes":0}`.
