# Worked examples
## Three-phase staff versus station occupancy
Canonical `{"s":10,"A":15,"G":30,"F":10,"C":5,"release_evidenced":true}` → `{"gap_start":25,"gap_end":55,"end":70,"station":60,"staff":30,"released":30}`.

Alternate `{"G":0}` → `{"gap_start":25,"gap_end":25,"end":40,"station":30,"staff":30,"released":0}`.

Synthetic durations: active A, released gap G, finishing F, closure C. Require explicit release evidence, including zero release. Gap=[s+A,s+A+G), end=s+A+G+F+C, station=A+G+F+C, staff=A+F+C, released=G. Verify all independent claims; no assumptions about service timing or real availability.

## Three-service precedence parallel span
Canonical `{"s":10,"A":20,"B":35,"C":40,"AB_resource":"RESOURCE-1","C_resource":"RESOURCE-2","observed_Bstart":30}` → `{"Aend":30,"Bstart":30,"Bend":65,"Cend":50,"elapsed":55,"sum":95,"overlap":40,"observed_match":true}`.

Alternate `{"observed_Bstart":29}` → `{"Aend":30,"Bstart":30,"Bend":65,"Cend":50,"elapsed":55,"sum":95,"overlap":40,"observed_match":false}`.

A precedes B on declared resource, C starts at s on distinct independently evidenced resource. Aend=s+A,Bstart=Aend,Bend=Bstart+B,Cend=s+C,elapsed=max(Bend,Cend)-s,sum=A+B+C,overlap=min(A+B,C). Explicit observed Bstart compared independently; false held. No real service schedule or duration advice.

[[Home]]
