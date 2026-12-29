# Duration snapshot override precedence

Offline synthetic record arithmetic only. No real customer, service, treatment, chemicals, health, calendar or booking data; no external tools or actual availability inference.

1. Validate input schema; require exact source/observed scope, revision, unit. Admin/group/item IDs mutually distinct; all evidence independently distinct, item observations default, provider_override, appointment_override, historical_snapshot. Literal nonblank aliases, no wildcard; unknown is not zero or explicit NONE/null no-slot. Missing admin on known subject held.
2. Require prior historical revision distinct from current declared revision; snapshot evidence separate and immutable. Explicit presence flag: true requires positive minutes, false literal NONE; contradictory absent value blocked. Select appointment if present, else provider if present, else default. history=recorded historical snapshot, delta=selected−history; compare all claims; no actual duration recommendation or editing.
3. Compare independent claims including every vector member. Invalid/malformed/duplicate evidence: blocked with null metrics and false claims_match. Valid claim mismatch or truthful false eligibility/observed_match: needs_information with computed values retained. Ready means record arithmetic only, never actual availability or authorization.

![Workflow](workflow.svg)

Canonical {"default_minutes":45,"provider_present":true,"provider_minutes":60,"appointment_present":false,"appointment_minutes":"NONE","historical_minutes":45,"historical_revision":"R1","current_revision":"R2"} → {"selected":60,"source":"provider","history":45,"delta":15}. Alternate {"appointment_present":true,"appointment_minutes":50} → {"selected":50,"source":"appointment","history":45,"delta":5}.

Additional independently identified/evidenced observations: historical_version_id, historical_version_evidence. Each distinct from all root and group IDs/evidence.
