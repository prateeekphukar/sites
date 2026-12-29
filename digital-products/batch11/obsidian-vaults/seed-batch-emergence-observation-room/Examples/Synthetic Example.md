---
kit_id: "seed-batch-emergence-observation-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Cutoff 2027-02-12 18:00Z; each batch recorded sown 2027-02-01 09:00Z.

| Batch | Cultivar | Sown count | Sowing ref |
|---|---|---:|---|
| B-A | CULT-A | 20 | SOW-A |
| B-B | CULT-B | 10 | SOW-B |
| B-C | CULT-C | 8 | SOW-C |
| B-D | CULT-D | 0 | SOW-D |
| B-E | CULT-E | 12 | SOW-E |

| Observation | Batch | Time UTC | Cumulative emerged | Ref |
|---|---|---|---:|---|
| O1 | B-A | Feb 7 10:00 | 4 | REF-O1 |
| O2 | B-A | Feb 12 10:00 | 13 | REF-O2 |
| O3 | B-B | Feb 10 10:00 | 0 | REF-O3 |
| O4 | B-C | Feb 15 10:00 | 2 | REF-O4 |
| O5 | B-D | Feb 10 10:00 | 0 | REF-O5 |
| O6 | B-E | Feb 10 10:00 | 13 | REF-O6 |

Expected fractions: B-A 65% (13/20, NOT (4+13)/20), B-B true 0% (0/10), B-C not yet observed at cutoff (null, 1 future observation), B-D undefined (0/0, null), B-E held overcount (>12, null). **2 assessable of 5 known distinct batches.** Duplicate O2 holds B-A; if earlier O1 = 15 and later O2 = 13, hold contradiction. Results document supplied observations only, not viability or predicted outcome.

## Related templates
- [[Templates/Batch Sowing Register|Batch Sowing Register]]
- [[Templates/Dated Emergence Evidence|Dated Emergence Evidence]]
- [[Templates/Observation Exceptions|Observation Exceptions]]
- [[Templates/Cutoff Emergence Review|Cutoff Emergence Review]]
- [[Home]]
