---
kit_id: "workshop-kit-component-completeness-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

| Kit | Project | Version | Ref |
|---|---|---|---|
| K-A | PAPER-X | V1 | REG-A |
| K-B | PAPER-X | V1 | REG-B |
| K-C | PAPER-X | V1 | REG-C |
| K-D | PAPER-X | V2 | REG-D |

Only supplied BOM: PAPER-X V1 requires 2 paper-sheet pieces (BOM-PAPER), 1 envelope piece (BOM-ENV).

| Record | Kit | Version | Component | Qty pieces | Ref |
|---|---|---|---|---:|---|
| R1 | K-A | V1 | paper-sheet | 2 | REF-R1 |
| R2 | K-A | V1 | envelope | 1 | REF-R2 |
| R3 | K-B | V1 | paper-sheet | 1 | REF-R3 |
| R4 | K-C | V1 | paper-sheet | 2 | REF-R4 |
| R5 | K-C | V1 | paper-sheet | 2 | REF-R5 |
| R6 | K-C | V0 | envelope | 1 | REF-R6 |

All supplied pack rows use project PAPER-X. Expected K-A complete recorded; K-B incomplete (paper-sheet short 1, envelope missing not zero); K-C held duplicate plus wrong-version envelope; K-D held empty exact-version BOM. **1 complete recorded out of 4 known kits; one incomplete, two held.** Extra component or overcount prevents complete. Zero required quantity needs a recorded zero if in authoritative BOM. No claims of actual packing, safety or readiness to distribute.

## Related templates
- [[Templates/Known Kit Register|Known Kit Register]]
- [[Templates/Versioned Component BOM|Versioned Component BOM]]
- [[Templates/Packed Component Evidence|Packed Component Evidence]]
- [[Templates/Kit Completeness Review|Kit Completeness Review]]
- [[Home]]
