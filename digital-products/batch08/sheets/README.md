# Peedeefff Sheets Kit • Batch 08

Six original service-operations and appointment-review dashboards, with navy/teal styling, high-contrast KPI cards, meaningful chart titles, low-position chart labels, validation rules, status highlights, and 200 preallocated rows per workbook. All data and references are synthetic. These are manual snapshot reviews, not calendar, payment, messaging, scheduling or booking software.

| Workbook | Independent workflow |
|---|---|
| appointment-attendance-outcome-audit.xlsx | Explicit UTC report range and past unique booking IDs; completed/no-show denominator versus cancellations; held/future/duplicate/unknown records excluded. Completed booked minutes represent booked, not actual service time or revenue. If eligible completed + no-show count is zero, the rate is blank (not assessable), not 0%. |
| cancelled-slot-waitlist-match.xlsx | Recorded cancelled slot evidence plus explicit opt-in and candidate-requirement evidence; matching service/provider, date, start/end window and required duration; conflicting reused slot facts and duplicate candidate pairs held. No offers, messages or bookings sent. |
| appointment-buffer-conflict-check.xlsx | Buffered appointment intervals compare against every other valid same-date row with shared provider OR resource. Same resource AND provider overlap is counted once per other slot. Exact end/start adjacency is nonoverlapping. Cross-midnight, duplicate and invalid intervals held; unknown or omitted rows can hide conflicts. |
| appointment-reschedule-state-reconcile.xlsx | Exact old/new ID and version against supplied linkage, old cancelled/superseded plus new active only; stale IDs/version, double-active, pending, missing and repeated/chain records held for review. |
| service-session-credit-reconcile.xlsx | One owner-supplied allowance with allowance evidence and up to three supplied session records; unique IDs checked across all tracker rows; Completed units only, Pending/Voided excluded. Remaining balance blank for held input or overage. Only reconciled balances count in credit dashboard sums. |
| appointment-confirmation-evidence-gate.xlsx | Explicit confirmed status and evidence linked to exact current slot ID/version, supplied permitted channel and matching recorded channel. Stale, missing, future evidence date, past slot or nonconfirmed status held. |

Family keys in the manifest identify equivalents across formats; matching Notion or Obsidian workflows are format variants rather than additional unique family counts.

## UTC and quantitative input rules

All timed input is UTC with a UTC calendar date and integer minutes since midnight (600 means 10:00 UTC; 1440 is midnight at the end of that date, exclusive). Do not enter local device times or Excel's fractional time display. Convert and verify in your source system first. Date-level checks deliberately exclude same-as-of-day cases where actual current time is unknown. Buffers and waitlist windows cannot cross midnight in this model; those intervals require separate review. Evidence references are manually supplied aliases, never verified against live systems. Service-unit counts are session/credit units, not currency, and no payment is inferred.

## Market context

These public market links provide domain context; neither their templates nor listing content were copied, and no current sales/rank/license claims are asserted:
- https://www.etsy.com/listing/4514550857/salon-appointment-booking-calendar-excel
- https://www.etsy.com/listing/4583181195/tutoring-business-tracker-session-log
- https://creatortree.gumroad.com/l/gmfdd
- https://n8n.io/workflows/21340-fill-cancelled-appointment-slots-from-a-google-sheets-waitlist-via-gmail/

## Import, build and verify

Upload XLSX to Google Drive and Open with Google Sheets, then save as Google Sheets if desired. Clear all synthetic examples (including intentionally held/invalid rows) and replace allowed data in white input cells. Preserve tinted formulas. Verify charts, validation and formulas after conversion. Native Google Sheets import and independent formula-engine recalculation remain unverified.

```sh
python -m pip install xlsxwriter openpyxl
python build_sheets.py
python verify_sheets.py
```

QA checks complete ZIPs, chart titles, conditional-format objects, validation, expected formula counts, tokenized balanced formula syntax, blank cached rows, independently expected synthetic positive and negative-case formula outputs and dashboard KPI values. Fixtures include duplicate booking IDs, unknown outcomes, cancellations and future dates; no opt-in, stale/candidate mismatch, conflicting repeated slot facts, missing requirements evidence, insufficient duration; shared-resource and shared-provider overlaps, adjacency, invalid buffer crossing midnight; stale links, pending and double-active reschedules; intra-row and cross-row duplicate session IDs, duplicate allowance IDs, overage and pending/voided credits; stale confirmation versions/IDs, channel mismatch, missing permission or evidence, and future confirmation dates. Caches are checked against independent expectations: this is not a full spreadsheet recalculation-engine test.

No actual appointment, customer/customer contact detail, calendar, payment, entitlement, legal claim, support message, or external action is made from these workbooks. Review authoritative booking, opt-in, evidence, allowance and current availability data before decisions; a matched or reconciled row is not permission to book, contact, charge, offer a credit or make a contractual decision.

## Independent QA: dashboard previews and native attendance logic

All six source workbooks were rendered locally and the six synthetic dashboards visually inspected. Title, formula-driven KPI values, labels and chart bars match the tested demonstration; [preview PNGs](previews/) are local workbook renders, not Google Sheets screenshots.

The attendance workbook was imported as a private native Sheets QA copy before its final zero-denominator correction. Three tabs, chart “Recorded Outcomes by Service: Completed / No-show / Cancelled”, 39 Tracker conditional rules, selected dropdown/date/minute validation and formulas were confirmed. Changing fictional Tracker E6 Completed→No-show preserved denominator 3 and changed rate 33.3%→66.7%, completed booked minutes 150→90. Duplicating A6 with A7 held both IDs, denominator 1, true 0% and held count 7. Restoring both regained [3,33.3%,1,150,5]. The exact final source C7 formula was then applied to the native QA copy; changing period to empty 2027-01-02 yielded denominator 0 / blank rate (not 0%), and restoring original 2027-01-01..30 restored [3,33.3%,1,150,5]. Corrected source XLSX and local render were retested. The final changed formula was tested natively; the final file with updated instructions was not separately re-imported. Other five native imports and native visual rendering remain unverified. No real appointments or sharing changed.

## Missing identifier regression repair (December 29)

A populated input row without its primary ID or review alias must be visible for correction, not silently ignored. All six workbooks now test the complete applicable input range (A:F, A:I, A:N, A:M, A:S, or A:M respectively): only a wholly empty input row returns blank; any populated input row with missing/whitespace primary A identifier returns an explicit `Held missing …` status. Dependent attendance minutes, padded interval/conflict and allowance calculations use the upstream validation status rather than column A. Held rows contribute no verified minutes, overlap-eligible interval, completed/remaining reconciled units or eligible attendance denominator. An unresolved interval may of course conceal a real conflict. Never treat holding/excluding it as a clearance decision.

The regenerated XlsxWriter outputs retain all original sample caches, charts, validation, formatting, original workbook properties and visual preview contents. An exact before/after ZIP comparison found only `xl/worksheets/sheet2.xml` changes; stripping formula text from that member gives identical bytes to the preceding source workbook. Across the six workbooks 2,800 intended Tracker formulas changed (1,200 direct status gates and 1,600 downstream formulas), with 89 same independently specified cached sample formula values and 21 same dashboard metrics verified. The existing historical manifest and preview files are unchanged. The zero-denominator attendance calculation remains blank when not assessable.

Run the static/cache checks and independent missing-ID regression runner:

```sh
python verify_sheets.py
python verify_missing_id_recalc.py
# Or restrict recalculation to a selected workbook:
python verify_missing_id_recalc.py --slug appointment-buffer-conflict-check
```

The Calc runner creates isolated temporary test copies clearing only synthetic Tracker A6 (retaining other input cells/formulas), discarding stale formula caches in the temporary test copies and requiring OOXML hard recalculation, compares recalculated dashboard and held/dependent cell values against explicit independent expected metrics and checks blank computed cells on the first wholly empty trailing row and row 205. It runs one workbook per LibreOffice process and writes actual passing engine readback to `missing-id-recalc.json`; failed/unfinished conversions must not be interpreted as passes. Calc output is discarded; final workbooks remain XlsxWriter outputs. Existing native QA copy claims above concern the older historical test; the separate exact repaired attendance source was also privately converted to native Sheets and clear/restore verified (held ID, completed minutes 0, dashboard [2, 50%, 1, 90, 6], restored [3, 33.3%, 1, 150, 5]). This is synthetic verification, not live booking, scheduling, credit entitlement, or messaging.

Targeted results: see [Native repair QA](NATIVE-REPAIR-QA.md) for exact final-source native Sheets stress checks and restoration. The [Calc proof record](missing-id-recalc.json) reports the successful confirmation workbook check (A6 clear, O6 held, dashboard [8,1,7] → [8,0,8], wholly empty rows 14 and 205 blank) against exact source hash; other Calc attempts were stopped once native checks covered all six. Earlier unsuccessful/stale-cache Calc conversions are not counted as passes.
