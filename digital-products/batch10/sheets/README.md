# Batch 10: reporting, controlled documents and member records

Six original offline-first workbooks with a Start Here tab, fictional input tracker, 200 preallocated rows, formula-linked dashboards, charts, validation, conditional formatting and input/calculation styling. White cells are inputs; seafoam cells contain formulas. A zero percentage denominator yields blank/undefined, not a misleading 0%.

| Workbook | Practical scope and independent sample outcomes |
|---|---|
| [Report Source Freshness Cutoff Gate](report-source-freshness-cutoff-gate.xlsx) | Latest manually recorded successful refresh and latest attempt at explicit UTC cutoff. 9 required source rows, 2 fresh, 7 stale/held, 22.22%; 1 optional. Exact 24 h accepted, 24 h 1 min stale, zero age/threshold accepted; failed, future, duplicate rows held. |
| [Report Required Partition Coverage](report-required-partition-coverage.xlsx) | Explicit source/partition/half-open period inventory versus received evidence. 7 distinct valid required keys, 1 covered, 6 not covered, 14.29%, 1 unexpected receipt, 1 invalid key. Duplicate keys, reused receipt, wrong period held. Chart counts raw rows rather than distinct keys. |
| [Controlled Document Distribution Acknowledgement](controlled-document-distribution-acknowledgement.xlsx) | Current issue versus each recipient's exact revision and chronological acknowledgement record. 9 assignment rows, 2 recorded matches, 7 other review rows, 22.22%; duplicate recipient, wrong revision, missing evidence, conflicting issue and chronology held. |
| [Superseded Document Copy Retrieval Audit](superseded-document-copy-retrieval-audit.xlsx) | Known copy aliases versus evidence of withdrawal/replacement. 10 rows, 2 recorded closures, 8 other review rows, 20%. Repeated copy/disposition evidence, inconsistent replacement revision, wrong chronology held. |
| [Membership Dues Evidence Allocation](membership-dues-evidence-allocation.xlsx) | Limited ledger with one member-period obligation and up to TWO distinct receipt allocations. 12 obligation rows, exact 1, partial/overallocated 3, waived/exempt 1, held 7. Currency/period/member mismatch, duplicate, unconfirmed and exempt allocation held. |
| [Membership Roster Effective Status Reconcile](membership-roster-effective-status-reconcile.xlsx) | 1–3 strictly chronological recorded join/pause/resume/leave events vs explicit snapshot. 12 rows, 4 matched, 2 mismatch, 6 held, 2 future events separate. Duplicate or invalid transitions held; never infer status from payment/attendance. |

## Start here

1. Open in Excel or import into Google Sheets. Use a private working copy with your own authorized data; supplied records are fictional. Clear all sample inputs before entering new records; preserve formulas. Each file supports rows 6–205 with freeze panes, filters, and validation. Extend formulas, validation, formatting and summary references together if needed. Do not paste untrusted formula-containing data.
2. Use consistent UTC timestamps, not implicit local timezone conversion. Cutoff is Dashboard C3 in time-sensitive workbooks. Date-based reporting periods are end-exclusive calendar dates. Supply evidence aliases, not actual private links, card numbers, emails, personal details or sensitive data. Formulas review supplied facts only, not source authenticity.
3. Counts distinguish rows and unique keys. Partition denominator includes valid distinct required source/key/period keys; invalid required key rows must be corrected. Omitted inventory cannot be detected. A "held" outcome means ambiguous or inconsistent records, never a factual accusation or successful review. Freshness is not data completeness.
4. Membership-dues workbook uses INR, USD, EUR, GBP explicitly; it counts cases, never sums unlike currencies. Each receipt alias may be used only once in this limited ledger. For split receipt allocations or more than two receipts, use a suitable detailed ledger and reconcile separately; never omit allocations. Waived/exempt requires explicit evidence, zero due and no allocation. No charging, collecting, membership access enforcement, accounting, financial or legal advice.
5. The roster workbook supports a simple Join → Pause/Resume/Leave sequence with date-times strictly increasing, ending at Leave. Longer histories, rejoin, unknown or missing baseline require separate review; do not truncate them. Valid future events are counted but excluded from the cutoff state.
6. Document acknowledgement is a recorded event, not proof someone read or understood. Withdrawal only concerns entered copies, not every copy in the world. No access revocation, file delete or compliance certification.

## Source and verification

Built independently with Python/XlsxWriter (BSD-2-Clause library, not vendored; https://xlsxwriter.readthedocs.io/license.html). Openpyxl is used for structural and cached-value QA, not native calculation. Public links in manifest.json are evidence of practical use cases, not copied products.

Rebuild with Python 3 + xlsxwriter and openpyxl installed:

    python build_sheets.py
    python verify_sheets.py

Independent single-workbook recalculation (temporary copy; never replace the original XlsxWriter design):

    mkdir -p /tmp/dues-recalc
    soffice --headless --convert-to xlsx --outdir /tmp/dues-recalc membership-dues-evidence-allocation.xlsx
    python verify_sheets.py --recalculated-dues /tmp/dues-recalc/membership-dues-evidence-allocation.xlsx

Static validation covers ZIP integrity, chart/title, formula token structure, input validation, cached blank/explicit sample results and hand-specified KPI values. See verification.json for actual evidence including any separately calculated workbook. Native Google Sheets import and rendered visuals are different types of proof; the builder makes no native import claim. Parent QA records any actual native check separately. No connector/API, real external contact, file modification, payment, receipt verification, user-account change, compliance, actual marketplace sale or revenue is claimed.

**Batch 10 validation completed:** 121 explicit cached sample formula cells, 29 KPI values and 2,200 preallocated Tracker formulas verified. Independent LibreOffice Calc headless recalculation of the final dues workbook matched all 417 Tracker and Dashboard formula cells (including blank held allocations, zero recorded allocation, exact match, partial and overallocated cases). Other four non-native workbooks have cached/structural checks only, not independent live calculation.

Parent sampled the exact final freshness workbook in native Google Sheets. It converted with three tabs, chart, 15 conditional rules and numeric/list validation; threshold 24→25 hours raised required fresh count 2→3 and freshness 22.2%→33.3% while reducing stale/held 7→6, then restored. All ten source scopes Optional yielded zero required rows, zero counts and blank required fraction; restored to original. Exactly 24 hours and zero age accepted; 24.02-hour case stale. Native visual rendering not verified; no account sharing change or real source refresh.

### Corrective regression — administrative row IDs
A populated partition row missing its administrative ID is held, but its otherwise valid distinct required logical key remains in the denominator. The O marker now follows the nonblank N review status instead of the administrative ID. Clear Tracker A7 in a copy: N7 must be "Held missing record ID", O7 remains 1; dashboard retains 7 distinct required keys, 1 covered, 6 not covered, 1/7 coverage, 1 unexpected receipt and 1 invalid key. Sales chart should have 1 covered, 0 missing, 2 held rows.
Completely empty inputs stay blank. Original sample caches and every chart/style are unchanged. Reproduce from the factory root with `python batch10/sheets/verify_missing_row_id_batch10_12.py`. Local synthetic LibreOffice verification is separate from native Google Sheets testing.
