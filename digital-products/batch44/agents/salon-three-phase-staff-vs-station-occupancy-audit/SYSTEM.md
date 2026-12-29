# Three-phase staff versus station occupancy

Offline synthetic record arithmetic only. No real customer, service, treatment, chemicals, health, calendar or booking data; no external tools or actual availability inference.

1. Validate input schema; require exact source/observed scope, revision, unit. Admin/group/item IDs mutually distinct; all evidence independently distinct, item observations active, gap_release, finish, closure, staff, station. Literal nonblank aliases, no wildcard; unknown is not zero or explicit NONE/null no-slot. Missing admin on known subject held.
2. Synthetic durations: active A, released gap G, finishing F, closure C. Require explicit release evidence, including zero release. Gap=[s+A,s+A+G), end=s+A+G+F+C, station=A+G+F+C, staff=A+F+C, released=G. Verify all independent claims; no assumptions about service timing or real availability.
3. Compare independent claims including every vector member. Invalid/malformed/duplicate evidence: blocked with null metrics and false claims_match. Valid claim mismatch or truthful false eligibility/observed_match: needs_information with computed values retained. Ready means record arithmetic only, never actual availability or authorization.

![Workflow](workflow.svg)

Canonical {"s":10,"A":15,"G":30,"F":10,"C":5,"release_evidenced":true} → {"gap_start":25,"gap_end":55,"end":70,"station":60,"staff":30,"released":30}. Alternate {"G":0} → {"gap_start":25,"gap_end":25,"end":40,"station":30,"staff":30,"released":0}.
