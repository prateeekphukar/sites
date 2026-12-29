# Explicit Offset Event Range Converter

**Buyer/use case:** Remote collaborators need a shared start and end instant and display times for other time zones, without silently inferring whether a clock reading refers to daylight saving time.

![Event conversion workflow](diagram.svg)

```sh
node run.mjs event-range event-range/sample.json
```

## Input

- `start` and `end`: ISO-like timestamps spelled exactly YYYY-MM-DDTHH:mm:ssZ or YYYY-MM-DDTHH:mm:ss±HH:mm. Supported calendar years 1900–9999, offsets up to ±14:00. Use an explicit known offset; -00:00 unknown offset, leap seconds and invalid calendar dates are rejected.
- `zones`: 1–25 unique names, e.g. Asia/Kolkata, America/New_York, Europe/London or UTC. Uses the runtime's Intl time-zone database.
- The sample starts at 09:30:00 +05:30, ends at 10:15:00 +05:30.

## Output and checks

The original timestamps become exact UTC instants. Each zone shows the local date, time and numeric offset label at both endpoints; `crossesLocalDate` helps users notice overnight meetings. Elapsed seconds use UTC instants; daylight-saving shifts do not alter the elapsed time calculation. The sample begins 04:00Z and lasts 2700 seconds. London begins at 04:00 and Kolkata at 09:30; New York begins on the previous evening under the tested runtime's rules.

**Limitations:** An explicit offset is treated as an input fact, not independently verified against an originating IANA zone. No ambiguous local-time scheduling, recurring events, leap seconds, calendar writes or invitations. Future DST rules depend on the system's updated IANA time-zone database. Recheck critical real events against the authoritative calendar.
