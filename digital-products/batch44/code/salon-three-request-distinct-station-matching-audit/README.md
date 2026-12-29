# All distinct matchings versus arbitrary permutation

Exactly three independently evidenced requests and three fictional station aliases. Explicit ordered Boolean compatibility matrix. Enumerate six permutations; compare claimed distinct assignment against allowed matrix, report all valid and lex first, not a booking.

## Run from batch44/code

`node run.mjs salon-three-request-distinct-station-matching-audit salon-three-request-distinct-station-matching-audit/sample.json`

`node run.mjs salon-three-request-distinct-station-matching-audit salon-three-request-distinct-station-matching-audit/adversarial.json`

Node 18+ no dependencies. Original fictional record arithmetic only. sample.json provides exact fields and required admin ID, scope/version/evidence alias, unit=record and completeInventory=true. Nested records need unique administrative id/evidence, distinct logical aliases, matching scope/version/unit. Literal aliases use ASCII letters/digits, dot, underscore, colon and hyphen; wildcard, blank, whitespace or malformed values hold. Explicit zero valid only where bounded; NONE is literal absent override, null only absent grid slot as declared. Canonical normalized result is exact JSON expected.json; malformed data holds with reason and no derived quantities, valid claim mismatch retains computed records. Both fixture pairs independently hand-calculated, actual CLI checks defined in test.mjs. Malformed root exits 1. No real staff/customer details, schedules, calendars, booking, hair/chemical/health advice or external actions.

![Synthetic arithmetic diagram](diagram.svg)
