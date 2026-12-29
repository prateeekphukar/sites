---
kit_id: "book-series-volume-ownership-coverage-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Series alias SER-A; list version V1.

| Volume | Edition | Required? | Ref |
|---|---|---|---|
| VOL-1 | ED-1 | yes | REQ-1 |
| VOL-2 | ED-2 | yes | REQ-2 |
| VOL-3 | ED-3 | yes | REQ-3 |
| VOL-4 | ED-4 | no | REQ-4 |

| Copy ID | Volume | Edition | Version | State | Ref |
|---|---|---|---|---|---|
| C1 | VOL-1 | ED-1 | V1 | owned | EV-C1 |
| C2 | VOL-1 | ED-1 | V1 | owned | EV-C2 |
| C3 | VOL-2 | ED-2 | V1 | borrowed | EV-C3 |
| C4 | VOL-3 | ED-X | V1 | owned | EV-C4 |
| C5 | VOL-4 | ED-4 | V1 | owned | EV-C5 |

Expected VOL-1 recorded owned covered, two distinct copies count ONE key; VOL-2 borrowed not owned; VOL-3 wrong edition held; VOL-4 optional covered. **1/3 required distinct keys=33.33%; optional 1/1 separate.** Reuse C1 also on VOL-2 holds both; unknown copy state held; no required scope => ratio null. No actual ownership/series completeness or purchase claims.

## Related templates
- [[Templates/Declared Volume Edition Inventory|Declared Volume Edition Inventory]]
- [[Templates/Recorded Copy Evidence|Recorded Copy Evidence]]
- [[Templates/Volume Ownership Exceptions|Volume Ownership Exceptions]]
- [[Templates/Required Coverage Review|Required Coverage Review]]
- [[Home]]
