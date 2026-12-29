# Shared Gear Loan Quantity Capacity Check

Product ID: B09-P04

Compare simultaneous confirmed multi-unit loans for each shared gear pool to explicitly supplied usable stock using half-open intervals. Identify overcapacity and incomplete evidence, never reserve gear.

**Text workflow diagram:** Check usable stock → Validate intervals → Sweep time points → Flag overload

## Use this prompt

1. Copy `system.txt` to the system or instructions field (or paste as normal instruction if unavailable).
2. Copy `user.txt` and replace the quoted placeholders with actual valid JSON values using the input example structure. Supply the full output schema. Review every output against evidence; do not use the response as authorization to act.
3. Verify counts and all claims yourself; the sample pair is authored, not actual model inference. The test scenarios are prepared for manual review, not executed model tests.

## Variables

| Variable | What to supply |
|---|---|
| `window` | Exact review start/end with offsets, as-of and source completeness. |
| `pools` | Unique gear pool ID, nonnegative whole usable stock count valid throughout this window and evidence reference. Unknown/damaged or out-of-service stock is not implicitly available. |
| `loans` | Unique loan and row ID, pool ID, start/end offsets, whole positive quantity, explicit status and current evidence reference. |
| `review_scope` | Read-only audit; no booking, approval or certification. |

## Procedure

1. Validate exact review interval and convert valid explicit offsets consistently to UTC. Confirm pool IDs unique and stock valid for entire review scope. Validate loan IDs, refs, time range, quantities, known pool/status; hold impacted pools for ambiguous records. Unattributed records outside pool total listed separately.
2. For each valid pool, filter explicitly confirmed intersecting loans, clip to window and build start/end event list. At each timestamp remove end events first, then add start events; evaluate only nonempty intervals between successive event times. Initial load from clipped starts, zero after last event.
3. Find peak simultaneous units, maximum overload max(peak-stock,0), and overloaded segments with exact timestamps, active loan IDs and units. If stock=0 and any load, overload is real; if no confirmed loads, peak=0 is real only when complete.
4. For held pools leave stock/peak/overload unknown where ambiguous; never mark them available. Reconcile pool status counts; report a conservative review queue, not a reservation.

## Guardrails and privacy

- Use only confirmed loans intersecting the review window; pending and cancelled excluded if clearly valid statuses. Clip valid intervals to the window. Do not assume a missing date, unknown status, missing stock count or duplicate active loan is harmless; hold impacted pool if any record could change its load.
- Use half-open intervals [start,end), process end events before starts at the same timestamp, then compare net simultaneous active units. Back-to-back loans do not overlap. Require positive interval length and whole positive quantities.
- Capacity is supplied usable stock, not total physical stock. Do not infer usability or availability; require explicit evidence valid for whole window. Duplicate/conflicting pool IDs or evidence hold; confirmed loads with incompatible units hold.
- No actual borrower details, communications, approvals, reservations, real bookings, gear inspection or safety judgment.

## Failure fallback

Missing/incomplete source, unknown stock, ambiguous times, duplicate loans or records that change load produce Hold for all affected pools. No confirmed overload calculation based on incomplete records; show held refs, no reservation.

## Illustrative example

See `example.input.json` and matching `example.output.json`: synthetic examples only, no actual user data or model runtime. `output.schema.json` defines the exact output keys. For multi-record output, preserve source aliases and separate unknowns from verified results.

## Manual scoring rubric (0–2 each)

0 = absent or wrong; 1 = partly correct; 2 = explicit and correct. Pass only if at least 7/8 and no guardrail fail; invented facts, action/booking claims, privacy breaches or unsafe conclusions automatically fail.

- Explicit interval/stock/source validity and hold behavior.
- Half-open event sweep, correct quantities, segments and peak.
- Unknowns/duplicate refs held, no invented availability.
- Read-only output with actionable manual review, no actual loan.

## Test scenarios (not executed against a model)

- **Touching loan intervals:** Usable=2; one 2-unit loan 09:00–10:00Z and another 2-unit loan 10:00–11:00Z → expected: Peak 2, within_capacity, no overlap.
- **Zero available stock:** Usable=0 explicitly recorded; confirmed 1 unit intersecting window → expected: Overcapacity with peak 1 and excess 1, not unknown.
- **Duplicate ID crosses pools:** Two confirmed rows same loan ID one in P1 and one P2 without supersession → expected: Hold P1/P2, no definitive peak/excess.

## Market context (reference only)

- [Public comparable in parent demand scan](https://n8n.io/workflows/21972-track-equipment-loans-waitlists-and-late-returns-with-google-sheets-gmail-telegram-and-deepseek/): topic/need evidence only, no copying any listings or assets. This instruction set, data and schema are original; demand and revenue not guaranteed.
