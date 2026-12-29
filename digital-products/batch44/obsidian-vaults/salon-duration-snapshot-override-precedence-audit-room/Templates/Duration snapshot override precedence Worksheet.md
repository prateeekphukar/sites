# Duration snapshot override precedence Worksheet
Scope ___ revision ___ unit minute admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
default independent ID ___ evidence ___
provider_override independent ID ___ evidence ___
appointment_override independent ID ___ evidence ___
historical_snapshot independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| default_minutes | ___ | 1..100000 |
| provider_present | ___ | explicit true/false |
| provider_minutes | ___ | positive minutes or literal NONE |
| appointment_present | ___ | explicit true/false |
| appointment_minutes | ___ | positive minutes or literal NONE |
| historical_minutes | ___ | 1..100000 |
| historical_revision | ___ | nonblank literal |
| current_revision | ___ | nonblank literal |

Require prior historical revision distinct from current declared revision; snapshot evidence separate and immutable. Explicit presence flag: true requires positive minutes, false literal NONE; contradictory absent value blocked. Select appointment if present, else provider if present, else default. history=recorded historical snapshot, delta=selected−history; compare all claims; no actual duration recommendation or editing.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| selected | ___ | ___ | ___ |
| source | ___ | ___ | ___ |
| history | ___ | ___ | ___ |
| delta | ___ | ___ | ___ |

Canonical values {"selected":60,"source":"provider","history":45,"delta":15}.

Admin/group/item IDs unique; evidence all distinct; scope/revision/unit exact. Unknown != zero or explicit no-slot/NONE. Invalid held null; valid mismatch held. No real service, health or booking action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

Independent observations:
historical_version_id ___
historical_version_evidence ___
