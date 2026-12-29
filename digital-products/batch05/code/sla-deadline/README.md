# Explicit Working-Block SLA Deadline Calculator

**Practical use:** A small service team estimates a promised response deadline when it already knows the relevant staffed working windows and remaining service minutes.

![Illustration](diagram.svg)

```sh
node run.mjs sla-deadline sla-deadline/sample.json
```

## Input

- `start`: exact offset timestamp like 2027-01-04T16:30+05:30 or UTC 2027-01-04T11:00Z. Format YYYY-MM-DDTHH:mm followed by Z or numeric offset ±HH:mm. Precision is one whole minute; no offset-less local timestamp, leap minute or unknown -00:00 offset. Offsets no greater than ±14:00; dates 1900–9999.
- `businessMinutes`: integer 1–525,600, the duration to consume.
- `workingBlocks`: up to 500 explicitly supplied continuous, non-overlapping {start,end} windows. The same timestamp validation applies; provide actual applicable hours, holidays, daylight changes and breaks yourself. Empty blocks are allowed but cannot produce a deadline. Order does not matter; touching blocks are allowed.

## Output and calculation

Convert all timestamps to exact UTC minute instants, sort windows, reject overlap to prevent double counting, clip each window against the requested start and consume its available minutes. A UTC deadline plus per-window allocation is returned only when all requested minutes are covered. Insufficient windows return a null deadline and remaining minutes. The interval endpoint can be the deadline.

In the synthetic example, 120 minutes from 16:30 IST takes 30 minutes on Monday and 90 minutes from Tuesday's 09:00–17:00 window; deadline is 2027-01-05T05:00Z (10:30 IST). No external data is referenced. Tests include explicitly offset DST transitions, overlap, unsorted intervals, exact finish, and missing coverage.

**Limitations:** No live calendar, holiday or timezone inference, local ambiguous times, business policy or contractual deadline guarantee. Explicit offset gives an instant, not proof the originating timezone/offset is correct. Do not rely on this for real customer commitments before validating hours and contractual terms.
