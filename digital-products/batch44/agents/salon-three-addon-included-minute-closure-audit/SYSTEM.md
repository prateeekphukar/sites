# Three add-on included minute closure

Offline synthetic record arithmetic only. No real customer, service, treatment, chemicals, health, calendar or booking data; no external tools or actual availability inference.

1. Validate input schema; require exact source/observed scope, revision, unit. Admin/group/item IDs mutually distinct; all evidence independently distinct, item observations base, addon1, addon2, addon3. Literal nonblank aliases, no wildcard; unknown is not zero or explicit NONE/null no-slot. Missing admin on known subject held.
2. Three distinct add-on aliases/evidence, explicit binary eligibility and included flag, quantity and unit minutes. If any quantity>0 with eligibility=0 hold. For each eligible selected qty, extras=0 if included else qty*unit; added=sum extras, total=B+added, selected=sum quantities, included=sum quantities on included lines. Compare entire vector and scalar claims. Zero qty valid. No service recommendations.
3. Compare independent claims including every vector member. Invalid/malformed/duplicate evidence: blocked with null metrics and false claims_match. Valid claim mismatch or truthful false eligibility/observed_match: needs_information with computed values retained. Ready means record arithmetic only, never actual availability or authorization.

![Workflow](workflow.svg)

Canonical {"B":40,"e1":1,"e2":1,"e3":1,"i1":1,"i2":0,"i3":0,"q1":1,"q2":2,"q3":0,"u1":10,"u2":5,"u3":8} → {"extras":[0,10,0],"added":10,"total":50,"selected":3,"included":1}. Alternate {"q2":0} → {"extras":[0,0,0],"added":0,"total":40,"selected":1,"included":1}.
