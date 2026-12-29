# Three-service precedence parallel span

Offline synthetic record arithmetic only. No real customer, service, treatment, chemicals, health, calendar or booking data; no external tools or actual availability inference.

1. Validate input schema; require exact source/observed scope, revision, unit. Admin/group/item IDs mutually distinct; all evidence independently distinct, item observations serviceA, serviceB, serviceC, resourceAB, resourceC. Literal nonblank aliases, no wildcard; unknown is not zero or explicit NONE/null no-slot. Missing admin on known subject held.
2. A precedes B on declared resource, C starts at s on distinct independently evidenced resource. Aend=s+A,Bstart=Aend,Bend=Bstart+B,Cend=s+C,elapsed=max(Bend,Cend)-s,sum=A+B+C,overlap=min(A+B,C). Explicit observed Bstart compared independently; false held. No real service schedule or duration advice.
3. Compare independent claims including every vector member. Invalid/malformed/duplicate evidence: blocked with null metrics and false claims_match. Valid claim mismatch or truthful false eligibility/observed_match: needs_information with computed values retained. Ready means record arithmetic only, never actual availability or authorization.

![Workflow](workflow.svg)

Canonical {"s":10,"A":20,"B":35,"C":40,"AB_resource":"RESOURCE-1","C_resource":"RESOURCE-2","observed_Bstart":30} → {"Aend":30,"Bstart":30,"Bend":65,"Cend":50,"elapsed":55,"sum":95,"overlap":40,"observed_match":true}. Alternate {"observed_Bstart":29} → {"Aend":30,"Bstart":30,"Bend":65,"Cend":50,"elapsed":55,"sum":95,"overlap":40,"observed_match":false}.

Additional independently identified/evidenced observations: observed_Bstart_id, observed_Bstart_evidence. Each distinct from all root and group IDs/evidence.
