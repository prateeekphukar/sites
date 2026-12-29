---
kit_id: "print-raster-effective-density-check-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

| Placement | Asset/version | User threshold | Req ref |
|---|---|---:|---|
| P-A | A-A/V1 | 300 PPI | REQ-A |
| P-B | A-B/V1 | 300 PPI | REQ-B |
| P-C | A-C/V1 | 300 PPI | REQ-C |
| P-D | A-D/V1 | 300 PPI | REQ-D |

| Observation | Placement | Asset/version | Pixel width × height | Placed width × height | Unit | Ref |
|---|---|---|---|---|---|---|
| O1 | P-A | A-A/V1 | 1200×600 | 101.6×50.8 | mm | EV-O1 |
| O2 | P-B | A-B/V1 | 1200×500 | 4×2 | in | EV-O2 |
| O3 | P-C | A-C/V1 | 600×600 | 0×2 | in | EV-O3 |
| O4 | P-D | A-D/V0 | 900×900 | 3×3 | in | EV-O4 |

Expected P-A placed 4×2 inches exact, horizontal 300 and vertical 300 PPI meet user threshold; P-B horizontal 300, vertical 250 below (do not average); P-C zero width held; P-D wrong version held despite apparent dimensions. **2 assessed of 4 distinct required placements, one recorded meets, one below, two held.** Duplicate O1 holds P-A; unknown unit cannot be converted. No actual image, export or printing process tested.

## Related templates
- [[Templates/Placement Requirement Register|Placement Requirement Register]]
- [[Templates/Observed Placement Metadata|Observed Placement Metadata]]
- [[Templates/Density Evidence Exceptions|Density Evidence Exceptions]]
- [[Templates/Directional Density Review|Directional Density Review]]
- [[Home]]
