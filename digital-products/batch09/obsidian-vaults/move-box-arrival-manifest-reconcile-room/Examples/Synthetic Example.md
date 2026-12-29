---
kit_id: "move-box-arrival-manifest-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events and values are fictional. No actual person, device, home or transaction.

| Dispatch ID | Destination | Ref |
|---|---|---|
| BOX-A | Kitchen | D-A |
| BOX-B | Office | D-B |
| BOX-C | Hall | D-C1 |
| BOX-C | Hall | D-C2 |

| Arrival ID | Observed room | Ref |
|---|---|---|
| BOX-A | Kitchen | A-A |
| BOX-B | Hall | A-B |
| BOX-D | Office | A-D |

Expected: BOX-A matched; BOX-B wrong room (Office vs Hall); BOX-C held duplicate, never assume latest; BOX-D unexpected arrival. **1 matched / 3 exceptions across 4 distinct IDs**. If a unique BOX-E dispatch is recorded with no arrival, add missing arrival, not a loss claim. If BOX-A loses A-A reference, hold instead of matching. A blank ID is an invalid row; record finding but do not count it as a different box.

## Related templates
- [[Templates/Dispatch Manifest|Dispatch Manifest]]
- [[Templates/Arrival Evidence|Arrival Evidence]]
- [[Templates/Exception Register|Exception Register]]
- [[Templates/Move Review|Move Review]]
- [[Home]]
