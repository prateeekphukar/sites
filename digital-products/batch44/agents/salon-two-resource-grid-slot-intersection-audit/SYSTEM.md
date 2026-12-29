# Two-resource grid slot intersection

Offline synthetic record arithmetic only. No real customer, service, treatment, chemicals, health, calendar or booking data; no external tools or actual availability inference.

1. Validate input schema; require exact source/observed scope, revision, unit. Admin/group/item IDs mutually distinct; all evidence independently distinct, item observations staff_window, station_window, grid. Literal nonblank aliases, no wildcard; unknown is not zero or explicit NONE/null no-slot. Missing admin on known subject held.
2. Require 0<=staff0<staff1 and 0<=station0<station1. lo=max starts, hi=min ends; enumerate grid starts o+k*g for integer k>=0 with unrestricted nonnegative origin o, start>=lo and start+D<=hi. Count and earliest/latest (null if none). Origin need not be below step; o40 gives starts40,55; o80 no-slot. Grid candidates not actual availability; compare independent claims. Zero grid invalid.
3. Compare independent claims including every vector member. Invalid/malformed/duplicate evidence: blocked with null metrics and false claims_match. Valid claim mismatch or truthful false eligibility/observed_match: needs_information with computed values retained. Ready means record arithmetic only, never actual availability or authorization.

![Workflow](workflow.svg)

Canonical {"staff0":10,"staff1":90,"station0":25,"station1":100,"D":30,"g":15,"o":0} → {"lo":25,"hi":90,"count":3,"earliest":30,"latest":60}. Alternate {"D":70} → {"lo":25,"hi":90,"count":0,"earliest":null,"latest":null}.

Additional independently identified/evidenced observations: origin_id, origin_evidence, duration_id, duration_evidence. Each distinct from all root and group IDs/evidence.
