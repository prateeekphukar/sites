---
kit_id: "language-correction-recurrence-check-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Review cutoff May 15 2027 18:00Z; each baseline correction verified May 1 10:00Z.

| Error key | Baseline context | Ref |
|---|---|---|
| ERR-A | CTX-A | B-A |
| ERR-B | CTX-B | B-B |
| ERR-C | CTX-C | B-C |
| ERR-D | CTX-D | B-D |
| ERR-E | CTX-E | B-E |

| Later event | Key | Context | Independent | Recorded UTC | Outcome | Ref |
|---|---|---|---|---|---|---|
| E-A | ERR-A | NEW-A | yes | May 10 10:00 | recurrence | L-A |
| E-B | ERR-B | NEW-B | yes | May 10 10:00 | corrected | L-B |
| E-C | ERR-C | NEW-C | yes | May 10 10:00 | unassessed | L-C |
| E-D | ERR-D | CTX-D | no | May 10 10:00 | corrected | L-D |

Expected ERR-A recurrence, ERR-B corrected, ERR-C unassessed, ERR-D held replay/non-independent despite later time, ERR-E missing. **2 assessed of 5 baseline keys; recurrence 1/2=50% of assessed records** (not all keys or proficiency score). If E-A time equals baseline, hold; if E-B duplicate row hold that key. Empty assessed denominator null. No real transcript or linguistic performance assessed.

## Related templates
- [[Templates/Verified Baseline Corrections|Verified Baseline Corrections]]
- [[Templates/Independent Later Evidence|Independent Later Evidence]]
- [[Templates/Recurrence Exceptions|Recurrence Exceptions]]
- [[Templates/Recurrence Review|Recurrence Review]]
- [[Home]]
