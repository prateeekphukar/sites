---
kit_id: "shared-gear-loan-capacity-check-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events and values are fictional. No actual person, device, home or transaction.

Pool POOL-A = 3 usable units, reference STOCK-A. Confirmed loans in UTC:

| Loan | Start UTC | End UTC | Qty |
|---|---|---|---:|
| L1 | 09:00 | 10:00 | 2 |
| L2 | 09:30 | 10:30 | 2 |
| L3 | 10:30 | 11:00 | 3 |

All times on fictional 2027-01-02. Sweep: 09:00 2; 09:30 4; 10:00 2; 10:30 end L2 before start L3 = 3; 11:00 0. **Peak 4 at 09:30, over by 1**. The boundary at 10:30 is not an overlap. A missing reference for POOL-B means hold; do not claim capacity. If L1 is repeated, hold affected pool instead of counting or dropping one duplicate. No actual bookings or gear checks.

## Related templates
- [[Templates/Usable Stock Register|Usable Stock Register]]
- [[Templates/Confirmed Loan Ledger|Confirmed Loan Ledger]]
- [[Templates/Boundary Sweep|Boundary Sweep]]
- [[Templates/Capacity Review|Capacity Review]]
- [[Home]]
