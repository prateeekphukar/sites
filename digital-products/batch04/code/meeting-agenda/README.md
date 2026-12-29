# Meeting Agenda Time Budget

**Buyer/use case:** A freelancer, small team or community organizer needs to fit decisions into a fixed meeting without guessing whether the plan will overrun.

![Time budget workflow](diagram.svg)

```sh
node run.mjs meeting-agenda meeting-agenda/sample.json
```

## Input

- `totalMinutes`: integer 1–1440.
- `reserveMinutes`: optional integer 0–total, held back at the end for delay/questions.
- `topics`: 1–100 entries, distinct nonblank names (max 120 characters), minimumMinutes 0–1440 and weight 1–100. Minimum is a hard allocation in this model; weight distributes spare minutes after meeting every minimum.
- Example: 45-minute meeting, five-minute reserve, three topics with minima 8,12,5 and weights 2,3,1.

## Output and checks

Available agenda minutes = total minus reserve. If minima exceed the available minutes, the result reports `feasible:false`, the exact shortage and no pretend schedule. Otherwise, spare integer minutes are allocated in weight proportions by largest remainder, ties in input order. The returned start/end minute offsets are contiguous, starting at 0; reserve follows the last item. The model conserves the total minutes. Review or manually repartition topics before using for a real meeting.

The sample budget is 40 agenda minutes plus 5 reserve. Expected allocation is 13, 20 and 7 minutes. Test coverage includes tie behavior, infeasible minimums, zero additional minutes, duplicate topic names and input errors.

**Limitations:** Does not book, notify or move calendar entries. It does not know the actual calendar, attendees or hidden travel buffers. No real meeting records needed for testing.
