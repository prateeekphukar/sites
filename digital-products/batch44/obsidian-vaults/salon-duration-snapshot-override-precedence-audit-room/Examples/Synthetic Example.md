# Worked examples
## Duration snapshot override precedence
Canonical `{"default_minutes":45,"provider_present":true,"provider_minutes":60,"appointment_present":false,"appointment_minutes":"NONE","historical_minutes":45,"historical_revision":"R1","current_revision":"R2"}` → `{"selected":60,"source":"provider","history":45,"delta":15}`.

Alternate `{"appointment_present":true,"appointment_minutes":50}` → `{"selected":50,"source":"appointment","history":45,"delta":5}`.

Require prior historical revision distinct from current declared revision; snapshot evidence separate and immutable. Explicit presence flag: true requires positive minutes, false literal NONE; contradictory absent value blocked. Select appointment if present, else provider if present, else default. history=recorded historical snapshot, delta=selected−history; compare all claims; no actual duration recommendation or editing.

## Three add-on included minute closure
Canonical `{"B":40,"e1":1,"e2":1,"e3":1,"i1":1,"i2":0,"i3":0,"q1":1,"q2":2,"q3":0,"u1":10,"u2":5,"u3":8}` → `{"extras":[0,10,0],"added":10,"total":50,"selected":3,"included":1}`.

Alternate `{"q2":0}` → `{"extras":[0,0,0],"added":0,"total":40,"selected":1,"included":1}`.

Three distinct add-on aliases/evidence, explicit binary eligibility and included flag, quantity and unit minutes. If any quantity>0 with eligibility=0 hold. For each eligible selected qty, extras=0 if included else qty*unit; added=sum extras, total=B+added, selected=sum quantities, included=sum quantities on included lines. Compare entire vector and scalar claims. Zero qty valid. No service recommendations.

[[Home]]
