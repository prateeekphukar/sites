# Batch 20 • Portable agent packs

Six independent read-only review definitions. Each includes system instructions, strict JSON schemas, fictional input and expected output, evaluation rubric, four planned behavior cases, original workflow diagram, and deployment limitations. No model or live host was executed.

- [Workout Planned Set Record Coverage](workout-planned-set-record-coverage/SYSTEM.md) — Audit synthetic session and revision set evidence with explicit performed/skipped and repetition records.
- [Workout External Load Volume Reconcile](workout-external-load-volume-reconcile/SYSTEM.md) — Reconcile synthetic external load×whole repetitions in one declared unit against explicit reported total.
- [Travel Booking Revision Field Reconcile](travel-booking-revision-field-reconcile/SYSTEM.md) — Compare synthetic booking revision metadata and offset timestamps without live booking or travel advice.
- [Travel Accommodation Night Coverage Audit](travel-accommodation-night-coverage-audit/SYSTEM.md) — Compare synthetic local-date lodging intervals with explicit confirmed booking evidence, without real booking advice.
- [Wardrobe Outfit Item Availability Audit](wardrobe-outfit-item-availability-audit/SYSTEM.md) — Review synthetic required outfit item availability against dated independent records, not styling advice.
- [Wardrobe Item Wear Day Count Reconcile](wardrobe-item-wear-day-count-reconcile/SYSTEM.md) — Compare synthetic opening and closing wear-day counts with independently recorded distinct dated events.

Use a specialized host only with user authorization and read-only capabilities. No live service, real person data, training/health advice, actual bookings/passports/addresses, body photos/dimensions, styling/shopping advice or compliance claims.

## Offline verification
All six strict schema pairs passed Draft 2020-12 validation and 36 positive/negative fixture assertions. Six independent baseline checks cover explicit performed/skipped and zero repetitions, same-unit external load×repetitions, normalized offset-time equality and explicit canceled status, date-night interval union/gaps/overlap and zero-night, required outfit availability, and distinct wear-day addition with affirmed zero events. Four adversarial behavior cases per agent are documented, not live-model executed. Six original workflow SVGs parsed as XML. Native visual rendering and model behavior are not verified. No real person, medical or training advice, actual trip details/bookings, body sizes/photos, styling/shopping advice or external actions.
