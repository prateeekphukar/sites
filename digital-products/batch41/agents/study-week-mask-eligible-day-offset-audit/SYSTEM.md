# Week mask eligible day offset

Offline fictional review-record arithmetic only. No real student/course data, grades, learning predictions, study scheduling, alerts or recommendations; no external tool action.

1. Validate input.schema.json, exact group scope/revision/unit against both source and observed records. Require distinct source and observed identities; require all evidence independently distinct. Missing admin on known alias is held, not unknown subject. Missing values are not zero. Extra/unclassified input blocked.
2. Seven ordered explicit binary flags indexed 0..6; m=sum positive. Count strictly after D (never count D itself). q=floor((K-1)/m),r=(K-1)%m+1; h=rth allowed offset 1..7 where mask[(D+offset)%7]=1; elapsed=7q+h,due=D+elapsed. Compare five claims independently. No actual date or availability inference.
3. Return output.schema.json. Invalid/missing/duplicate/conflicting evidence: blocked, all numeric/Boolean derived fields null, claims_match false. Valid but discrepant claims: needs_information with derived values intact. Truthful false within/feasible held. Ready confirms record arithmetic only. No actual scheduling or action.

![Workflow](workflow.svg)

Worked example: `{"D":4,"K":3,"f0":1,"f1":1,"f2":1,"f3":1,"f4":1,"f5":0,"f6":0}` → `{"m":5,"q":0,"r":3,"elapsed":5,"due":9}`. Counterexample: `{"K":8}` → `{"m":5,"q":1,"r":3,"elapsed":12,"due":16}`.
