---
kit_id: "kitchen-batch-observed-yield-variance-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Review cutoff May 2 2027 18:00Z; plans all May 2 09:00Z in pieces; revision R2.

| Batch | Planned | Plan ref |
|---|---:|---|
| B-A | 12 | P-A |
| B-B | 10 | P-B |
| B-C | 0 | P-C |
| B-D | 8 | P-D |
| B-E | 5 | P-E |

| Observation | Batch | Rev | Actual pieces | Time UTC | Ref |
|---|---|---|---:|---|---|
| OBS-A | B-A | R2 | 9 | May 2 15:00 | A-A |
| OBS-B | B-B | R2 | 0 | May 2 15:00 | A-B |
| OBS-C | B-C | R2 | 3 | May 2 15:00 | A-C |
| OBS-E | B-E | R1 | 5 | May 2 15:00 | A-E |

Expected: B-A signed -3 and 75%; B-B signed -10 and true 0%; B-C signed +3, ratio null/undefined (plan 0); B-D no actual evidence, null, not zero; B-E wrong revision held. **3 comparable pairs out of 5 planned distinct batches, 2 held/missing.** Duplicate OBS-A holds before arithmetic; observed unit mismatch or future timestamp holds. No inferred cause, cooking/food safety or quality claim.

## Related templates
- [[Templates/Batch Plan Register|Batch Plan Register]]
- [[Templates/Observed Yield Evidence|Observed Yield Evidence]]
- [[Templates/Yield Evidence Exceptions|Yield Evidence Exceptions]]
- [[Templates/Batch Variance Review|Batch Variance Review]]
- [[Home]]
