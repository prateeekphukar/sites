# Peedeefff | Batch 17 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, accounts, payments, pattern content, actual vehicle or personal data, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not legal, financial, tax, sewing, driving or maintenance advice, valuations or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff inclusive. Wholly blank input rows ignored, populated missing logical keys held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are integer declared units or signed minor currency units where relevant; recorded fuel volume allows positive decimals up to six places. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Consignment Item Custody State Reconcile

Manually declared versioned item/owner authority and permitted venue aliases. Start not_received/NONE, intake to declared venue, transfers between permitted venues, sold or returned terminal with NONE. Strict chronological unique event evidence and exact predecessor/successor; invalid chain has no final confirmed state. No legal disposition, ownership proof, actual inventory action, payout or contact.

Input columns:

- `consignment-item-custody-state-reconcile.authority.csv`: `item owner version intake_venue allowed_venues authority_id approved snapshot_at evidence`

- `consignment-item-custody-state-reconcile.events.csv`: `item owner version event_id kind from_state from_venue to_state to_venue occurred_at evidence`

Example: `python consignment_item_custody_state_reconcile.py samples/consignment-item-custody-state-reconcile.authority.csv samples/consignment-item-custody-state-reconcile.events.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/consignment-item-custody-state-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/consignment-item-custody-state-reconcile.svg).

## Consignment Sale Statement Line Coverage

Exact declared statement period/version/owner/venue and currency, expected sale keys and signed integer minor units. Known required key with missing expectation admin remains in denominator. Compare statement line evidence, never pool currencies or calculate payout/commission. Currency code format is three uppercase letters, no official code lookup.

Input columns:

- `consignment-sale-statement-line-coverage.statements.csv`: `statement period version owner venue currency statement_admin snapshot_at evidence`

- `consignment-sale-statement-line-coverage.expected.csv`: `statement period version sale_key item owner venue currency expected_minor required expectation_admin snapshot_at evidence`

- `consignment-sale-statement-line-coverage.lines.csv`: `statement period version sale_key item owner venue currency amount_minor line_id recorded_at evidence`

Example: `python consignment_sale_statement_line_coverage.py samples/consignment-sale-statement-line-coverage.statements.csv samples/consignment-sale-statement-line-coverage.expected.csv samples/consignment-sale-statement-line-coverage.lines.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/consignment-sale-statement-line-coverage.expected.json`. Workflow diagram: [SVG](diagrams/consignment-sale-statement-line-coverage.svg).

## Sewing Fabric Piece Reservation Check

Manually measured rectangular piece and distinct full-length reservation records. Only identical declared mm or cm units, integer length sum vs available length and separate width test; zero available length explicitly valid with no reservation. Does not optimize layout, suggest cuts, nesting, garment fit, fabric shopping or sewing instructions.

Input columns:

- `sewing-fabric-piece-reservation-check.pieces.csv`: `piece version unit length width piece_admin snapshot_at evidence`

- `sewing-fabric-piece-reservation-check.reservations.csv`: `piece version unit reserved_length required_width reservation_id observed_at evidence`

Example: `python sewing_fabric_piece_reservation_check.py samples/sewing-fabric-piece-reservation-check.pieces.csv samples/sewing-fabric-piece-reservation-check.reservations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/sewing-fabric-piece-reservation-check.expected.json`. Workflow diagram: [SVG](diagrams/sewing-fabric-piece-reservation-check.svg).

## Sewing Pattern Piece Cut Count Reconcile

Versioned pattern/view required piece aliases and manually observed count, per declared key exactly one observation; distinct key denominator includes known required key with missing administrative alias; explicit zero count is valid, no observation is not zero. No actual pattern content, instructions, sizing, fit or cut advice.

Input columns:

- `sewing-pattern-piece-cut-count-reconcile.required.csv`: `pattern version view piece required_count requirement_admin snapshot_at evidence`

- `sewing-pattern-piece-cut-count-reconcile.counts.csv`: `pattern version view piece observed_count observation_id observed_at evidence`

Example: `python sewing_pattern_piece_cut_count_reconcile.py samples/sewing-pattern-piece-cut-count-reconcile.required.csv samples/sewing-pattern-piece-cut-count-reconcile.counts.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/sewing-pattern-piece-cut-count-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/sewing-pattern-piece-cut-count-reconcile.svg).

## Vehicle Trip Odometer Coverage Audit

Declared synthetic vehicle and integer odometer half-open interval. Distinct evidence intervals; exact matching version/unit, no extrapolation, gaps/overlaps by interval sweep, adjacent valid. Zero window and zero/reversed/outside trip rows held; no route, mileage tax, trip purpose, driving or maintenance advice.

Input columns:

- `vehicle-trip-odometer-coverage-audit.windows.csv`: `vehicle interval version distance_unit opening closing window_id snapshot_at evidence`

- `vehicle-trip-odometer-coverage-audit.trips.csv`: `vehicle interval version distance_unit start end trip_id observed_at evidence`

Example: `python vehicle_trip_odometer_coverage_audit.py samples/vehicle-trip-odometer-coverage-audit.windows.csv samples/vehicle-trip-odometer-coverage-audit.trips.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/vehicle-trip-odometer-coverage-audit.expected.json`. Workflow diagram: [SVG](diagrams/vehicle-trip-odometer-coverage-audit.svg).

## Vehicle Full Fill Interval Fuel Evidence

Explicit complete-log declaration, distinct exact opening/closing full-fill anchor evidence, intermediate partial fills, positive same-unit Decimal volumes. Opening volume is validated but excluded: closing plus partials only. Distinct same-vehicle intervals overlapping or touching in time, or sharing a same-unit odometer range/boundary, are held; v1 does not support a shared anchor boundary. Distance per volume is descriptive arithmetic of recorded evidence, not measured true vehicle efficiency, driving, tax or maintenance advice. No real vehicles or routes.

Input columns:

- `vehicle-full-fill-interval-fuel-evidence.intervals.csv`: `vehicle interval version distance_unit volume_unit opening_odo closing_odo opening_at closing_at complete_log interval_admin snapshot_at evidence`

- `vehicle-full-fill-interval-fuel-evidence.fills.csv`: `vehicle interval version distance_unit volume_unit odo volume kind fill_id observed_at evidence`

Example: `python vehicle_full_fill_interval_fuel_evidence.py samples/vehicle-full-fill-interval-fuel-evidence.intervals.csv samples/vehicle-full-fill-interval-fuel-evidence.fills.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/vehicle-full-fill-interval-fuel-evidence.expected.json`. Workflow diagram: [SVG](diagrams/vehicle-full-fill-interval-fuel-evidence.svg).
