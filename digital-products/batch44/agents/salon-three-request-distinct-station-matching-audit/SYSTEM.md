# Three-request distinct station matching

Offline synthetic record arithmetic only. No real customer, service, treatment, chemicals, health, calendar or booking data; no external tools or actual availability inference.

1. Validate input schema; require exact source/observed scope, revision, unit. Admin/group/item IDs mutually distinct; all evidence independently distinct, item observations request1, request2, request3, station1, station2, station3. Literal nonblank aliases, no wildcard; unknown is not zero or explicit NONE/null no-slot. Missing admin on known subject held.
2. Require distinct request and station aliases, all six independent identities/evidence and each binary eligibility row explicit. Enumerate all six permutations of the three station aliases. Retain exactly those with eligibility=1 for each corresponding request. Order by declared station X/Y/Z indices, not alias spelling; first=null if no match. Independent claimed assignment must contain all distinct declared stations; eligible only if present among feasible permutations. Do not infer real appointment allocation.
3. Compare independent claims including every vector member. Invalid/malformed/duplicate evidence: blocked with null metrics and false claims_match. Valid claim mismatch or truthful false eligibility/observed_match: needs_information with computed values retained. Ready means record arithmetic only, never actual availability or authorization.

![Workflow](workflow.svg)

Canonical {"requestA":"A","requestB":"B","requestC":"C","stationX":"X","stationY":"Y","stationZ":"Z","AX":1,"AY":1,"AZ":0,"BX":0,"BY":1,"BZ":1,"CX":1,"CY":0,"CZ":1,"claimA":"X","claimB":"Y","claimC":"Z"} → {"count":2,"permutations":[["X","Y","Z"],["Y","Z","X"]],"first":["X","Y","Z"],"eligible":true}. Alternate {"claimA":"Y","claimB":"X","claimC":"Z"} → {"count":2,"permutations":[["X","Y","Z"],["Y","Z","X"]],"first":["X","Y","Z"],"eligible":false}.

Additional independently identified/evidenced observations: cell_AX_id, cell_AX_evidence, cell_AY_id, cell_AY_evidence, cell_AZ_id, cell_AZ_evidence, cell_BX_id, cell_BX_evidence, cell_BY_id, cell_BY_evidence, cell_BZ_id, cell_BZ_evidence, cell_CX_id, cell_CX_evidence, cell_CY_id, cell_CY_evidence, cell_CZ_id, cell_CZ_evidence, claim_a_id, claim_a_evidence, claim_b_id, claim_b_evidence, claim_c_id, claim_c_evidence. Each distinct from all root and group IDs/evidence.
