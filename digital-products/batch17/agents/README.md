# Batch 17 • Portable agent packs

Six independent read-only review definitions. Each includes system instructions, strict JSON schemas, fictional input and expected output, evaluation rubric, four planned behavior cases, original workflow diagram, and deployment limitations. No model or live host was executed.

- [Consignment Item Custody State Reconcile](consignment-item-custody-state-reconcile/SYSTEM.md) — Reconcile recorded custody transitions for synthetic consignment item/owner/venue authority tuples.
- [Consignment Sale Statement Line Coverage](consignment-sale-statement-line-coverage/SYSTEM.md) — Compare supplied expected consignment sale lines to matching statement records using signed integer minor units.
- [Sewing Fabric Piece Reservation Check](sewing-fabric-piece-reservation-check/SYSTEM.md) — Compare declared piece dimensions and aggregate independent length reservations without layout or cutting advice.
- [Sewing Pattern Piece Cut Count Reconcile](sewing-pattern-piece-cut-count-reconcile/SYSTEM.md) — Compare supplied abstract required piece counts with separately recorded cut quantity evidence.
- [Vehicle Trip Odometer Coverage Audit](vehicle-trip-odometer-coverage-audit/SYSTEM.md) — Audit synthetic odometer interval coverage with explicit union, gaps, overlaps and zero movement.
- [Vehicle Full Fill Interval Fuel Evidence](vehicle-full-fill-interval-fuel-evidence/SYSTEM.md) — Compare explicit full-fill anchors and intervening partial fill records for bounded synthetic volume/distance ratio.

Use a specialized host only with user authorization and read-only capabilities. No live service, real identity, legal disposition, copyrighted patterns, driving/maintenance, cutting/fit, tax/financial advice or payout or compliance claims.

## Batch-specific offline checks
All six strict schema pairs pass Draft 2020-12 validation and 36 positive/negative fixture instance assertions. Six independent hand-authored baseline fixture checks cover custody chronology, signed line variance, reservation lengths/width, abstract piece counts, odometer union/gaps/overlaps, and closing-plus-partial fuel quantity/distance. Four planned adversarial cases per pack were documented, not live-model executed. Six workflow SVGs parse as XML. These checks establish neither native visual rendering nor runtime model behavior or actual evidence.
