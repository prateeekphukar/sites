---
kit_id: "report-required-partition-coverage-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

| Required source | Slice | Period | Ref |
|---|---|---|---|
| SRC-A | day-01 | W01 | INV1 |
| SRC-A | day-02 | W01 | INV2 |
| SRC-B | day-01 | W01 | INV3 |

| Receipt | Source | Slice | Period | Checksum token | Ref |
|---|---|---|---|---|---|
| RC1 | SRC-A | day-01 | W01 | C1 | EX1 |
| RC2 | SRC-B | day-01 | W01 | C2 | EX2 |
| RC3 | SRC-B | day-01 | W01 | C3 | EX3 |
| RC4 | SRC-A | day-02 | W02 | C4 | EX4 |

Expected: SRC-A day-01 W01 covered; day-02 W01 missing; SRC-B day-01 W01 held conflicting receipt (C2 versus C3); EX4 out-of-period extra. **1 covered / 3 required distinct keys = 33.33%**, two unresolved required, one extra. Duplicate INV1 adds no denominator unit but holds that tuple. Empty required scope means coverage null, not 100%. No review of actual contents or checksum calculation.

## Related templates
- [[Templates/Required Slice Inventory|Required Slice Inventory]]
- [[Templates/Received Slice Evidence|Received Slice Evidence]]
- [[Templates/Coverage Exceptions|Coverage Exceptions]]
- [[Templates/Coverage Review|Coverage Review]]
- [[Home]]
