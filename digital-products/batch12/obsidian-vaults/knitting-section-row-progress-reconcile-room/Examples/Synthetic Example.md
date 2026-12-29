---
kit_id: "knitting-section-row-progress-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

| Section | Version | Required interval | Explicit state | Ref |
|---|---|---|---|---|
| SEC-A | R2 | 1–8 | records expected | REQ-A |
| SEC-B | R2 | 1–5 | explicit zero | REQ-B |
| SEC-C | R2 | 1–6 | unknown | REQ-C |
| SEC-D | R2 | 1–6 | records expected | REQ-D |
| SEC-E | R2 | 1–4 | records expected | REQ-E |

| Record | Section | Version | Inclusive interval | Ref |
|---|---|---|---|---|
| R1 | SEC-A | R2 | 1–3 | EV-R1 |
| R2 | SEC-A | R2 | 5–8 | EV-R2 |
| R3 | SEC-D | R2 | 1–4 | EV-R3 |
| R4 | SEC-D | R2 | 4–6 | EV-R4 |
| R5 | SEC-E | R2 | 1–4 | EV-R5 |

Expected SEC-A 7/8=87.5%, gap row 4; SEC-B explicit 0/5=0%, whole interval missing; SEC-C unknown/null, no inferred gap; SEC-D overlap (row 4) held, no double count; SEC-E 4/4=100% complete recorded. **3 assessable among 5 known, 1 complete, 1 held, 1 unknown.** If R2 started row 4, adjacency valid and SEC-A 8/8. A record for R1 version or extending outside section holds. These are row-number records, not pattern content or proof of actual knitting.

## Related templates
- [[Templates/Versioned Section Interval|Versioned Section Interval]]
- [[Templates/Completed Row Range Evidence|Completed Row Range Evidence]]
- [[Templates/Range Exceptions|Range Exceptions]]
- [[Templates/Section Progress Review|Section Progress Review]]
- [[Home]]
