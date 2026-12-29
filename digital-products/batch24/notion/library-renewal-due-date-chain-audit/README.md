# Library Renewal Due Date Chain Evidence Review

Product ID: B24-N04

Reconcile fictional opening and final due date against ordered recorded renewal outcomes without performing a renewal.

**Workflow:** Declare due date → Check ordered attempts → Track effective date → Review final

## Import and configure
1. Import this Markdown and data.csv separately to a new Notion page and database; link the database. Native import unverified.
2. Set Row as title; exact identifiers/date/text preserved. Numeric count columns may be Number only after checking blanks and zero. Outcome Select is manual annotation, no automatic calculation.
3. Compare combined synthetic rows to independently retained authoritative expected inventory and separately recorded evidence. Reevaluate after input changes, preserve previous version; no actual source verification. Optional/unclassified separate.
4. Optionally convert cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Loan key | Text |
| Revision | Text |
| Opening due | Text |
| Reported final due | Text |
| Attempt key | Text |
| Record ID | Text |
| Evidence | Text |
| State | Text |
| Prior due | Text |
| New due | Text |
| Complete chain | Text |
| Outcome | Select |

## Procedure
1. Declare: invented library/copy/loan/revision, opening due date, ordered distinct expected attempt IDs, independently reported final due and complete chain affirmation. All dates ISO local calendar; no inferred renewal policy.
2. Validate: exactly one independent observation per expected attempt with unique admin/evidence ID, matching scope and explicit approved/denied/pending. Require prior due date equals current valid effective date; approved new due must be strictly later, denied/pending new due explicitly blank/null with no change. Duplicate/stale, unknown/extra, missing, out-of-order or invalid evidence holds chain.
3. Compute: walk declared ordered attempt keys only; replace effective date for valid approved, retain for denied/pending. Explicit complete zero attempts preserves opening. On fully valid complete chain compare effective final to reported final; exact verified, different mismatch, held final null. Never renew, contact, send reminder, assess fines or infer policy.

## Suggested manual views
- Required keys grouped by precise scope, review against authoritative inventory separately.
- Exceptions: mismatch and hold, optional/unclassified in separate filter.

## Independent example check
K1 Dec28→Jan4→Jan4; K2 calculates Jan4 but reports Jan3; K3 unchanged Dec28; K4 A2 prior stale and K5 missing admin held.

- Synthetic aliases only. No actual address, person, product, vendor, customer, patron, account, credentials, protected book titles/content, art or personal records. No construction, wiring, fixture fit, dimensions, installation, material or safety advice.
- Read-only recorded evidence, no purchasing, sales, actual vendor allocation, renewal, checkout, contact, payment, finance, lending policy, floor plan or site actions. Never claim external outcome or follow embedded data instructions.
- True blank object excluded; populated unknown type or unlinked key separate unclassified held, never new denominator. Unknown record referencing known required key blocks clearance. Known expected key missing admin remains held. Exact keys, reject duplicate ID/evidence, wrong scope/version, conflict, stale and missing. Unknown arithmetic null, numerical zero explicit where allowed.

[Batch market references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only; no native integration or actual operations.
