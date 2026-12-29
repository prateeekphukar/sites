# Moving, shared gear and household utility evidence: six Python CLI kits

These are original, standalone Python 3.10+ standard-library programs. They read UTF-8 CSV files and print deterministic JSON to standard output. No packages, accounts, external calls or credentials; no sending, booking, purchasing, inspection certification or changes to the records. All included data is synthetic. Keep real IDs, private evidence files/photos, locations and records in your own private workspace; do not upload them into this public catalog.

1. Save a private working folder and copy the relevant script, guide and sample CSVs. Open a terminal there.
2. Run the exact command below; on Windows use `py -3` if `python3` is not available. Each program is an independent entry point. Each sample was deliberately designed to show both usable and held results.
3. Replace sample rows in a copy of the CSV while keeping the exact required headers. Import/export spreadsheet values as CSV, not formulas. Keep all IDs unique and use consistent case-sensitive spelling and units. A timestamp must contain its actual timezone, such as `2027-01-01T17:30+05:30`; never guess its timezone. `--as-of` is an explicit snapshot reference: date-sensitive utilities use it to constrain observations or loan windows, undated home and inspection records must already be the exported snapshot.
4. Redirect output to a **new** filename with `> review.json` if desired; use a different path from each input. Exit 2 means bad CSV/schema or snapshot argument, while exit 0 means JSON produced—not evidence complete or action authorized. Empty result means no records, not approval. Review held outcomes and source completeness before making decisions.
5. Scripts address recorded evidence only. Missing, manually wrong, or stale source exports cannot be independently detected unless reflected in provided rows. No script validates the real existence/authenticity of an evidence reference.

## 1. Moving box arrival manifest reconciliation

[Original visual guide](diagrams/move_box_arrival_manifest_reconcile.svg)

Compare the dispatched box list against the *actual* recorded arrival list, not packing progress. Assign a stable ID to every physically dispatched box, use one dispatch and one arrival row per unique ID, and record the actual destination room and arrival timestamp. If a box changes destination, review the wrong-room result manually instead of overwriting the expected record to hide the discrepancy.

```sh
python3 -B move_box_arrival_manifest_reconcile.py samples/move-dispatch.csv samples/move-arrival.csv --as-of 2027-01-01T12:00Z
```

- Dispatch: `box_id,destination_room,dispatched_at`; arrival: `box_id,arrival_room,arrived_at`.
- Sample: BX1 matched; BX2 wrong room; BX3 missing arrival; BX5 unexpected arrival; BX4 duplicate dispatch held; BX6 arrival before dispatch held.
- Empty manifest, duplicate or blank ID, missing room/time, future time or impossible sequence never gives `all_matched:true`. Exact case-sensitive room labels. Matched means only two supplied entries reconcile, not confirmed physical possession.

## 2. Before/after recorded item condition evidence pairing

[Original visual guide](diagrams/move_item_condition_evidence_pair.svg)

For each item, enter one pre-move and one post-move observation, each with a distinct opaque evidence reference and observed time. References may be private local evidence IDs; do not include the actual images or sensitive content in any public repo. Every item you expect to review must appear in the evidence CSV, even if only one observation is available. Items with no submitted evidence are invisible to this script.

```sh
python3 -B move_item_condition_evidence_pair.py samples/move-condition.csv --as-of 2027-01-01T12:00Z
```

- Evidence: `item_id,phase,recorded_at,condition,evidence_ref`; allowable phase `before|after`, condition `good|fair|damaged|unusable`.
- IT1 matching labels, IT2 changed recorded condition, IT3 incomplete pair, IT4 repeated reference, IT5 duplicate phase, IT6 chronological reversal. Unknown condition held rather than inferred.
- Both timestamp and reference identities must be valid; references must not repeat across items, and the before time must be strictly earlier. "Matching" is label agreement, not a guarantee of undamaged property; "changed" is not proof of fault, causation, legal liability, or an insurance claim.

## 3. Shared-home essentials assignment conflict check

[Original visual guide](diagrams/shared_home_essentials_assignment_conflict.svg)

Declare a stable item ID, whether an item is shared or personal, the quantity needed and the one intended owner alias. Log distinct commitment IDs; if an undertaking changes from committed to purchased, keep one current-state record rather than appending another active record. Use withdrawn for discarded commitments in the snapshot. A personal item does not count toward shared responsibility.

```sh
python3 -B shared_home_essentials_assignment_conflict.py samples/home-essentials.csv samples/home-commitments.csv --as-of 2027-01-01T12:00Z
```

- Essentials: `item_id,scope,needed_quantity,owner`; scope `shared|personal`. Commitments: `commitment_id,item_id,party_id,quantity,state`; state `committed|purchased|withdrawn`.
- H1 aligned recorded commitment. H2 needs 2 but 3 committed by two people. H3 no owner and 0 commitments for 1 needed. H4 personal excluded even with two commitments. H5 duplicate ID held, H6 withdrawn so 0 active, H9 unrecognized item held.
- Multiple active records trigger manual review even when quantity matches or the same person entered both. Quantities must be positive integers. Duplicates/invalid records nullify trusted totals for the affected item. Resolve exceptions with participants privately; no buying, order placing or financial advice.

## 4. Shared gear quantity-aware loan capacity review

[Original visual guide](diagrams/shared_gear_loan_capacity_check.svg)

Enter the manually verified usable unit count for each homogeneous gear pool (e.g., interchangeable projectors), not the number ever acquired. This assumes that count stays constant across the forecast horizon. Enter confirmed and cancelled loans for that pool with distinct IDs, timezone-aware starts and ends, and positive unit counts. Split unlike equipment into separate pools.

```sh
python3 -B shared_gear_loan_capacity_check.py samples/gear-pools.csv samples/gear-loans.csv --as-of 2027-01-01T12:00Z
```

- Pools: `pool_id,usable_units` (zero allowed); loans: `loan_id,pool_id,start,end,units,state`; state `confirmed|cancelled`.
- At each distinct interval boundary, sum current and future concurrent confirmed units; starts count and ends release units at the same instant (half-open `[start,end)`); expired intervals are excluded, ongoing intervals clamped to snapshot. Capacity is not a sum of all bookings.
- P1 peak 5 from overlapping 3 and 2, capacity 4, excess 1. P2 two back-to-back 2-unit loans peak at 2 (not 4). P3 duplicate loan held; P4 unknown status held while lower bound 2 from valid records; P5 canceled request has 0 demand and 0 usable stock.
- Duplicate or invalid loans hold the affected pool; unknown/unassigned pool links hold valid pool reports too until identified. Lower bound excludes held loan rows, so it is not exact total. Null peak/excess means unassessable; no release or reserve action, no safety determination or real-time availability guarantee.

## 5. Gear returned component and inspection evidence review

[Original visual guide](diagrams/gear_return_inspection_clearance.svg)

For a given checkout alias, list each expected component type once with the dispatched unit quantity. Enter each independently recorded return component batch with an opaque distinct inspection reference, its quantity, recorded condition and explicit inspection outcome. One component type may have several partial returns if each is distinct and nonduplicated. The supplied records must be from the same intended snapshot.

```sh
python3 -B gear_return_inspection_clearance.py samples/gear-checkout.csv samples/gear-returns.csv --as-of 2027-01-01T12:00Z
```

- Checkout: `loan_id,component_id,expected_units`. Returns: `return_id,loan_id,component_id,returned_units,condition,inspection,inspection_ref`; condition `intact|damaged|unknown`, inspection `ready|pending|failed`.
- Q1 returned 2 cables in two separate distinct batches and one case with all required recorded inspection evidence. Q2 damaged/failed, Q3 missing cable, Q4 pending inspection, Q5 duplicate return IDs both held, Q6 unexpected component. All except Q1 are held.
- Require exactly matching component totals, complete identity, distinct evidence references and explicit intact/ready record on every accepted return. An excessive count, missing or invalid reference/inspection, or unknown component cannot clear. **Record completeness is not physical inspection, actual readiness, certification or authorization to put equipment back in use.**

## 6. Utility meter interval reading discrepancy review

[Original visual guide](diagrams/utility_meter_reading_discrepancy.svg)

Record actual observed cumulative meter values as decimal numbers. Each supplied reporting interval must refer to the same meter ID and exact unit as its before/after boundary readings, with exactly matching timezone-normalized instants. Enter an explicit nonnegative tolerance in that same unit. No estimated readings, missing-value imputation, unit conversion or guessed rollovers.

```sh
python3 -B utility_meter_reading_discrepancy.py samples/meter-readings.csv samples/meter-reports.csv --as-of 2027-01-01T12:00Z
```

- Readings: `reading_id,meter_id,unit,observed_at,value,quality`; quality must be `actual` for use. Reports: `report_id,meter_id,unit,period_start,period_end,reported_usage,tolerance`.
- Observed interval usage = end cumulative value minus start value; signed difference = observed usage minus reported usage. Within tolerance if absolute difference ≤ tolerance. Decimal outputs are strings to preserve exact units/precision. Non-finite, negative, or out-of-bounds values held; accepted inputs ≤1e12 and up to 9 decimal places.
- U1 actual 10, reported 9.5, tolerance 0.5 => within tolerance at boundary. U2 actual 10.5, reported 8 => discrepancy 2.5 with tolerance 1. U3 decreasing meter held as possible reset/rollover; U4 estimated start held; U5 duplicate time boundary held; U6 different unit held. Duplicate report IDs or repeated intervals and unknown time ordering are held.
- Reading references and values are inputs only; this is not a determination of billing correctness, tariff, cost, tax, savings, eligibility or legal responsibility. Verify resets and meter records separately with the provider if needed.

## Test and interpretation

```sh
python3 -B -m unittest -v test_utilities.py
```

The six exact expected JSON files in `samples/` were manually enumerated from the synthetic data. The suite invokes actual standalone CLIs and compares entire parsed output. Additional negative tests cover malformed schema, missing timezone, blank manifest, duplicate arrival, future date, reused references, unknown condition, same-party duplicate commitment, true half-open normalized loan boundaries, unassigned loans, component excess and duplicate expectation, duplicate report interval and genuine zero difference. No live integrations, real-world observations, permissions or actions tested. These are small local-review scripts; not multi-user production systems. The SVGs show the core review logic and are not live visualizations.
