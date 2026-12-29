# Included quantities versus added minutes

Three distinct fictional add-on records, explicit eligibility and included flags, nonnegative quantities and unit minutes. Ineligible positive quantity held. Included quantities contribute zero extra minutes. Compare totals and independent per-row extras.

## Run from batch44/code

`node run.mjs salon-three-addon-included-minute-closure-audit salon-three-addon-included-minute-closure-audit/sample.json`

`node run.mjs salon-three-addon-included-minute-closure-audit salon-three-addon-included-minute-closure-audit/adversarial.json`

Node 18+ no dependencies. Original fictional record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=minute and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded; NONE is literal absent override, null only absent grid slot as declared. Canonical normalized result is exact JSON expected.json; malformed data holds with reason and no derived quantities, valid claim mismatch retains computed records. Both fixture pairs independently hand-calculated, actual CLI checks defined in test.mjs. Malformed root exits 1. No real staff/customer details, schedules, calendars, booking, hair/chemical/health advice or external actions.

![Synthetic arithmetic diagram](diagram.svg)
