# Peedeefff • Procurement and administration mini tools (batch 05)

Five standalone original local Python 3.10+ utilities. Each reads only the explicitly passed CSV input, prints JSON and exits. Nothing edits data, logs into a service, submits a purchase order, changes a timetable, sends an email, pays anyone, deletes a document or guarantees parcel compliance. Fixtures are fictional; use them first. Before replacing fixtures, ensure the data is authorized for local processing and keep actual identifiers and outputs private.

| Tool | Useful scenario | Flow |
|---|---|---|
| PO receipt reconciliation | Receiving clerk needs to spot shortages and excess stock | PO lines → received units → outstanding + exceptions |
| Supplier performance | Small purchaser checks observable delivery and acceptance data | Actual shipment records → denominators → on-time/quality measures |
| Retention review | Document owner sets review reminders from approved intervals | Reference dates + hold flags → review queue, not deletion |
| Rota gap audit | Coordinator checks confirmed worker coverage | Shifts + confirmations → overlap checks → reliable gaps |
| Parcel limit checker | Dispatch assistant compares measured dimensions to supplied limits | Measurements + explicit limits → axis-specific exceptions |

## 1 • Reconcile PO physical quantities

```sh
python3 po_receipt_reconcile.py samples/purchase-orders.csv samples/receipts.csv
```

Purchase-order headers: `po_id,line_id,sku,ordered_units`. Receipt headers: `receipt_id,po_id,line_id,sku,received_units`. Use one unique receipt-line ID per row (distinct even if multiple lines came from the same receiving document). PO+line pairs must be unique. Quantities are positive whole units, ≤999,999,999 per row, and all must use the same unit-of-measure for their matching SKU. Text identifiers are exact strings; leading zeros are preserved. Multiple receipt rows sum only if the PO/line and SKU match. Unknown lines and wrong SKUs are separately flagged, not silently allocated. Duplicate receipt IDs or order lines abort rather than risk double-counting. No price, tax, invoice payment or warehouse stock updates are performed. The demo yields one matched line, one 2-unit shortage, one 1-unit overage, and two unmatched receipt exceptions.

**Workflow:** 📦 Physical counts → 🔑 Exact PO+line+SKU → ⚠️ Hold exceptions → 📊 Outstanding/surplus.

## 2 • Supplier quality and lead-time report

```sh
python3 supplier_performance_report.py samples/supplier-shipments.csv
```

CSV: `shipment_id,supplier_id,ordered_date,promised_date,actual_date,received_units,rejected_units`. One unique shipment per row, observed deliveries only. Use ISO dates; promised and actual cannot precede ordered. Received units must be positive whole numbers; rejected must be between zero and received. The on-time rate is shipments received on or before promise over observed shipments; unit acceptance is accepted units over total received; mean lead days uses order to actual receipt. Rates are rounded to two decimal places (half-up). The sample VENDOR-A returns 50.00% on-time, 90.00% unit acceptance, 5.00 mean lead days. No composite score or supplier ranking: a small sample warning appears below five observed shipments, and absent/unreceived shipments must not be omitted if you need a fuller performance study (this script does not measure them).

**Workflow:** 🧾 Observed shipments → 📅 Date differences → 🧮 Separate denominators → 📊 Transparent measures.

## 3 • Document review queue

```sh
python3 retention_review_queue.py samples/retention-records.csv --as-of 2027-01-01 --horizon 30
```

CSV: `record_id,category,reference_date,review_after_days,hold`. Use non-sensitive aliases instead of confidential document names. Reference dates are owner-provided and must not be in the future relative to the selected as-of date. Choose calendar-day interval 0–36,500 from your own applicable policy, with zero meaning same-day review. Hold state is yes/no/unknown; yes or unknown always gets a hold verification priority even if the nominal date is in the future. Otherwise, review date = reference date + supplied days; due today is included in REVIEW_DUE, and upcoming through the inclusive horizon (0–365 days). A review date is a reminder to verify the current policy and hold situation, **not** a deletion or disposal instruction. No legal advice, classification of actual records, or file inspection is provided. The example gives two review-due, one hold, one unknown hold, and one later record.

**Workflow:** 📁 Explicit alias/date → 🧮 Supplied calendar interval → 🛑 Hold gate → 🗓️ Review list.

## 4 • Rota coverage gap audit

```sh
python3 rota_gap_audit.py samples/shifts.csv samples/assignments.csv
```

Shifts: `shift_id,start,end,required_headcount`. Assignments: `shift_id,worker_id,status`. Use explicit ISO UTC offsets on all timestamps; end must follow start. Required headcount is 1–9,999. Each shift ID and shift/worker pair is unique; unknown shift IDs fail validation. Status is confirmed/tentative/cancelled, and only confirmed counts initially. At most 1,000 assignments per run. Overlapping confirmed assignments by the same worker cannot supply reliable coverage on either shift, so they are excluded from the conservative headcount and listed as conflicts. Adjacent end/start boundaries are not overlaps. Sample gaps are one on SHIFT-A, one on SHIFT-B, zero on SHIFT-C; the tentative worker is excluded. Does not check labor law, staffing skill, fatigue, rest, travel time, medical/industrial staffing or contractual requirements. It creates no shifts or invitations; verify actual coverage manually.

**Workflow:** 🕒 Shifts → 👥 Confirmed assignments → ⚠️ Interval overlap → 📊 Conservative gaps.

## 5 • Package dimension and weight checker

```sh
python3 parcel_limit_checker.py samples/parcels.csv
```

CSV: `package_id,length_cm,width_cm,height_cm,weight_kg,max_length_cm,max_width_cm,max_height_cm,max_weight_kg,orientation`. Every measurement is a positive decimal with ≤7 integer digits and ≤4 fractional digits; use centimeters and kilograms consistently. Enter final measured external packed dimensions and gross weight, and the actual current numerical limits yourself. Package IDs must be unique. Orientation `fixed` compares named dimensions directly; `rotate` permits swapping the orthogonal axes of a rectangular package by matching sorted sides. It does **not** model irregular shapes, diagonals, fit of contents, packaging strength, volumetric weight, girth/combined carrier rules, dangerous goods, or route-specific rules. No engineering or safety guarantee is implied; a within-limit result only means the measured values meet the individually supplied numbers. Exact boundary is permitted. Sample package 2 exceeds longest side by 5 cm and weight by 0.5 kg.

**Workflow:** 📏 Measured exterior → 🔄 Explicit orientation mode → 🔢 Per-axis numeric check → 🚩 Excess list.

## Verification

```sh
python3 -B -m unittest -v test_utilities.py
```

Unit tests cover synthetic totals, matching and mismatching receipts, duplicate IDs, quality denominator and dates, hold overrides and review boundary cases, overlapping and adjacent shifts including missing offsets, and fixed versus rotating parcel comparisons with exact decimal boundaries. The five actual command-line examples also run against the included fixtures. No external platform, carrier, business registry, real schedule, retention policy, or external account is required or used.
