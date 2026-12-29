# Post-grace minutes → step deduction

Whole minute offsets; ceil positive post-grace delay / step; lower protective floor constrained to never raise original. Compare independent reported adjusted points with separate receipt.

## Run from code directory

`node run.mjs academic-explicit-late-step-deduction-reconcile academic-explicit-late-step-deduction-reconcile/sample.json`

Node 18+, no dependencies. All examples are fictional practice records, not real students, grades, school rules or guidance. Never use for official decisions. Input JSON uses one exact version/scope, completeInventory=true, unique policyEvidence and required logical aliases; each record has type submission, admin id, item, evidence, matching version/scope. See provided sample for exact fields. Whole point quantities bounded 0..100000, positive maxima when required, bps integer 0..10000; ratio display floors bps after exact arithmetic. Blank required fields hold, explicit zero is valid where declared. Duplicate IDs/evidence, wrong scope/type, missing or extra logical rows hold. Wholly empty rows ignored; missing admin retains known logical denominator; missing logical alias separately counted. Top-level malformed fields exit 1; held record data returns JSON exit 0. Eligible means inventory verified, not final match or computed feasibility. No external actions. Compare expected.json for independent hand-calculated counterexample.
