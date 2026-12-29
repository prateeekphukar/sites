# Household, assignment and creator review utilities — batch 07

Six separate original Python 3.10+ stdlib CLIs with synthetic examples and explicit review-only boundaries. Every program reads the explicitly named local CSV files and prints a JSON report; no document, purchase, timetable, pantry record, assignment, creator asset, permission or account is modified. No network or API credentials. Review status means consistency or reference presence in supplied input, not verification of any real evidence.

| Utility | Everyday need | Original workflow |
|---|---|---|
| Warranty evidence | Gather purchase and issue references before contacting a retailer yourself | 🧾 Purchase record → 📅 Date review → 📋 Evidence gap |
| Pantry label-date queue | See recorded label dates in chronological order | 🥫 Item + quantity/units → 🏷️ Label date → 🗓️ Review ordering |
| Assignment capacity | Compare remaining estimates to explicitly available pre-deadline slots | 📝 Estimates + 🕒 Slots → ⚠️ Exclude overlaps → 📊 Cumulative gaps |
| Submission evidence | Check rubric and attachment reference coverage for a selected version | 📚 Rubric → 📎 Current attachment reference → 🧾 Receipt evidence |
| Asset permission scope | Check recorded versions/channels/date windows against planned uses | 🖼️ Proposed use → ⏳ Matching scope records → 🛑 Conflicts held |
| Attribution completeness | Match provided source and credit metadata to each recorded usage | 🔎 Source/version → 🏷️ Credit metadata → ✅ Exact reference comparison |

## 1 • Warranty evidence readiness

```sh
python3 warranty_evidence_readiness.py samples/warranty-items.csv --as-of 2027-01-03
```

CSV headers: `item_id,purchase_date,purchase_proof_ref,policy_ref,stated_end_date,issue_date,issue_ref`. Each item ID must be nonblank and unique. Enter dates in YYYY-MM-DD using your own records; leave unknown fields blank. Evidence references may be non-sensitive local aliases. Invalid dates, issue before purchase, ended-before-purchase and purchase/issue dates after as-of hold first. Missing evidence fields hold next. If the stated end date has passed as of the selected day or the issue date exceeds it, RECORDED_DATE_REVIEW_REQUIRED is shown (not a denial). Exact date boundary is not flagged as passed. Otherwise a full supplied packet is marked RECORDED_PACKET_COMPLETE, never entitlement. Sample outcomes: packet complete, date review, missing purchase proof, invalid date. Reference values are not printed; no proof files are opened, claims filed, eligibility inferred or legal advice given.

## 2 • Pantry use-first label-date review

```sh
python3 pantry_use_first_review.py samples/pantry-items.csv --as-of 2027-01-03 --horizon 7
```

Headers: `item_id,quantity,unit,label_date,label_type`. Unique nonblank item IDs. Quantity is a decimal with up to 7 integer digits, up to 4 fractional digits and no negative value; units are user-supplied, so never aggregated across records. Label type is best_before/use_by/other/unknown; dates in YYYY-MM-DD. Invalid dates/quantities/units/types are in a separate invalid bucket. Valid zero quantities are separated; blank date or unknown type is a separate unknown bucket. Valid dated entries sort by date then ID; date ≤ as-of is DATE_REVIEW_DUE, then upcoming within inclusive horizon (0–365 days), then later. **Labels are review reminders only.** The script does not assert food is safe/unsafe or tell you to eat, store, freeze or throw away food. Sample: dates Jan 1, Jan 6, Feb 1; one unknown, one invalid, one zero-quantity record.

## 3 • Assignment deadline capacity check

```sh
python3 assignment_deadline_capacity.py samples/deadline-assignments.csv samples/capacity-slots.csv --as-of 2027-01-03T08:00:00Z
```

Assignments: `assignment_id,deadline,remaining_minutes`. Slots: `slot_id,start,end,usable_minutes`. Give every timestamp an explicit UTC offset, e.g. Z or +05:30. Minutes are nonnegative whole values with up to six digits; all slots belong to a **single shared** capacity pool. Slot start must be at or after as-of; end > start; usable minutes cannot exceed whole interval length. Zero usable slots contribute nothing. Max 200 slots. Invalid/past slots are held and excluded; overlap uses half-open intervals (adjacent slots are fine), and every positive-usable overlapping slot is explicitly held and excluded. Held invalid/past assignment estimates make other assignment statuses unresolved; their diagnostic cumulative numbers only include valid records. Assignments with the same deadline share the cumulative remaining estimate and only safe slots ending by that deadline count (no inferred fractional slot availability). A gap is the positive difference. Sample early estimate 70 vs 90; shared later estimate 120 vs 90, gap 30; two overlapping slots and one invalid slot are excluded. This is a feasibility review based on estimates; no assignment answers, allocation, scheduling, calendar calls or completion guarantee.

## 4 • Assignment submission evidence check

```sh
python3 assignment_submission_evidence.py samples/submissions.csv samples/rubric-requirements.csv samples/submission-evidence.csv samples/submission-receipts.csv
```

Assignments: `assignment_id,current_version`. Requirements: `assignment_id,criterion_id,rubric_ref,attachment_required` (yes/no). Evidence: `assignment_id,criterion_id,evidence_version,attachment_ref`. Receipts: `assignment_id,submission_version,receipt_ref`. The criterion is a reference to user-provided rubric material, not an answer or grade; required attachment references must match current assignment version. Blank rubric, missing/current attachment gaps and absent rubric criteria are held. Stale evidence/receipts are counted but not accepted. Distinct nonblank current receipt references must be unique; multiple distinct references hold for manual review, duplicate same reference does not create a second receipt. A current receipt alone does not repair rubric/attachment gaps. Unknown assignment/criterion rows are counted and excluded. No reference contents are exported or examined. Sample: recorded evidence and receipt present, stale attachment hold, criterion evidence with missing receipt, conflicting receipts. The script never answers the assignment, contacts a school, submits work, certifies compliance or verifies a receipt with the platform.

## 5 • Asset usage scope review

```sh
python3 asset_usage_scope_review.py samples/permissions.csv samples/planned-uses.csv
```

Permission records: `permission_id,asset_id,asset_version,channel,valid_from,valid_until,decision`. Proposed uses: `usage_id,asset_id,asset_version,channel,usage_date`. Supply recorded statements yourself with unique IDs, exact version and inclusive YYYY-MM-DD start/end windows (end cannot precede start). Decision allowed/denied/unknown. A permission channel may be an intentional `*` wildcard; proposed usage channel must be explicit. All matching statements must agree; unknown and conflicting statements hold, denial holds, and no applicable record (e.g. expired, different version/channel) holds. An allowed-only match is RECORDED_PERMISSION_MATCH, **not a grant, license interpretation, legal advice or proof of actual rights**. Review source evidence with qualified assistance as needed. Sample: one recorded match; wildcard allow versus channel deny held; version/date mismatch held; denial held; unknown held. No external contact or user publication.

## 6 • Asset attribution completeness

```sh
python3 asset_attribution_completeness.py samples/attribution-sources.csv samples/attribution-uses.csv
```

Sources: `asset_id,asset_version,source_ref,title,credit_id,credit_text,credit_format`. Uses: `usage_id,asset_id,asset_version,displayed_credit_id,displayed_credit_format`. Use provided source/title/credit metadata only, never make up author or license fields. Leave unknown metadata blank. For each usage instance there must be exactly one source record for its exact asset version; multiple records (even identical) hold for confirmation. Blank source fields hold; missing displayed credit fields hold; mismatch between recorded credit ID+format and displayed fields holds. A match is RECORDED_ATTRIBUTION_FIELDS_MATCH, not proof of text visibly appearing, authorship, license, or legal compliance. Reference, title and credit text are not printed. Sample: match; no version record; source gap; displayed format mismatch; displayed credit missing; multiple source records. No external publication or asset analysis.

## Verify all tools

```sh
python3 -B -m unittest -v test_utilities.py
```

Synthetic tests cover missing evidence and invalid dates, date-list buckets and boundaries, same-deadline cumulative estimates, overlapping/past/invalid slots, stale and missing submission evidence, receipt conflicts, record-window boundaries, contradictory permissions, missing attribution, duplicate source and usage identifiers. Each documented CLI sample is executed and checked. All user data remains local; no network, account or GitHub action is included.
