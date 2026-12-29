# Original cohort and cutoff separate

Three distinct fictional original order records with exactly one linked observation each; half-open original sale cohort [start,end), inclusive return observation cutoff. Outside cohort, later-than-cutoff separated; denominator zero gives null.

## Run from batch33/code

`node run.mjs return-original-sale-cohort-unit-rate-reconcile return-original-sale-cohort-unit-rate-reconcile/sample.json`

Node 18+ no dependencies. Original fictional minor-unit metadata only. sample.json provides fields and exact scope/version/evidence alias (completeInventory=true), unit FICTIONAL_MINOR. Nested records need unique administrative id/evidence and matching scope/version/unit. Missing values, duplicate IDs/logical aliases, unknown links, incorrect record count, illegal integer bounds or chronology hold. Explicit zero accepted only where specified; zero denominator null, not zero. Malformed data returns JSON held; malformed root exits 1. expected.json contains an independent hand-computed counterexample. No real payment/refund ledger, provider logic, tax, accounting or eligibility guidance, recommendations, external actions or financial records. Arithmetic record checks only.

![Synthetic arithmetic diagram](diagram.svg)
