---
kit_id: "utility-meter-reading-discrepancy-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events and values are fictional. No actual person, device, home or transaction.

Fictional interval INT-A on meter M-A, unit kWh, UTC Jan 1 00:00 to Feb 1 00:00, report 45 kWh (REP-A), tolerance 2 kWh. Actual start 100 (OBS1), actual end 150 (OBS2), both exact same meter/unit/boundary. **Observed 50, absolute difference 5 > 2, outside tolerance.** INT-B meter M-B, m3, report 3, tolerance 1; start 10 actual, end 13 estimated. Hold estimated even though numerical difference would be zero. Negative delta 12−20 = −8 is held as potential reset/rollover, never guess. With actual start=end and report 0, tolerance 0, valid within tolerance. A boundary reading on another meter cannot match. No bill or provider action.

## Related templates
- [[Templates/Interval Register|Interval Register]]
- [[Templates/Reading Evidence|Reading Evidence]]
- [[Templates/Discrepancy Worksheet|Discrepancy Worksheet]]
- [[Templates/Evidence Review|Evidence Review]]
- [[Home]]
