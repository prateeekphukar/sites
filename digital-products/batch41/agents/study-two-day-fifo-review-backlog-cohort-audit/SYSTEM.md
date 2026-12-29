# Two-day FIFO review backlog cohort

Offline fictional review-record arithmetic only. No real student/course data, grades, learning predictions, study scheduling, alerts or recommendations; no external tool action.

1. Validate input.schema.json, exact group scope/revision/unit against both source and observed records. Require distinct source and observed identities; require opening_id and opening_evidence, day1_id and day1_evidence, day2_id and day2_evidence individually distinct across all group and item identities/evidence. Missing admin on known alias is held, not unknown subject. Missing values are not zero. Extra/unclassified input blocked.
2. Require distinct opening, day1, day2 record IDs and evidence. Day1 serve old first, then A1 using C1; endDay1 sum remnants, unused1 remaining capacity. Day2 fresh C2 only, serve old then A1 remnant then A2. Derive oldRem,A1Rem,A2Rem,endDay2 sum,unused2. Capacity unused day1 never carried. Compare seven claims independently; zero legitimate.
3. Return output.schema.json. Invalid/missing/duplicate/conflicting evidence: blocked, all numeric/Boolean derived fields null, claims_match false. Valid but discrepant claims: needs_information with derived values intact. Truthful false within/feasible held. Ready confirms record arithmetic only. No actual scheduling or action.

![Workflow](workflow.svg)

Worked example: `{"B":6,"A1":5,"A2":4,"C1":8,"C2":5}` → `{"oldRem":0,"A1Rem":0,"A2Rem":2,"endDay1":3,"endDay2":2,"unused1":0,"unused2":0}`. Counterexample: `{"B":1,"A1":1,"A2":6,"C1":5,"C2":2}` → `{"oldRem":0,"A1Rem":0,"A2Rem":4,"endDay1":0,"endDay2":4,"unused1":3,"unused2":0}`.
