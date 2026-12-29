# Pantry Label-Date Review Queue

Product ID: B07-P02

Organize user-supplied pantry label transcriptions and quantities into a review queue. This is inventory record organization only; never assess edibility or tell the user to consume, discard or donate food.

**Text workflow diagram:** Transcribe exact label → Separate types → Order review queue → Fill record gaps

## Use this prompt

1. Copy `system.txt` into instructions, or paste it first if your interface has no separate instruction field.
2. Copy `user.txt` and replace all template values with actual valid JSON. The schema is embedded and provided separately as `output.schema.json`.
3. Manually review all outputs against your actual evidence and rubric. Samples are fictional, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `pantry_items` | Array with item aliases, exact label wording, observed label date/type, transcription confidence, quantity/unit, package state and storage location if provided. |
| `as_of` | Review date/time and timezone. |
| `review_rules` | Owner preferences for record review order, not consumption rules; choose date-sorted review for readable dates and separate unclear records. |
| `constraints` | Scope is inventory label organization only; no edibility, discard, nutritional or food safety decisions. |

## Procedure

1. Create one record per alias with exact label words and observed date type; identify ambiguous or missing transcriptions.
2. Keep observed readable dates visibly ordered from earliest to latest; record only a date-review priority, not urgency to consume.
3. List unclear/missing records separately for package recheck. Preserve units and do not add incompatible quantities.
4. Produce a manual record review queue; note limitations and any missing source facts. No consumption/edibility outcome.

## Guardrails and privacy

- Do not infer label dates or label types. Keep best-before, use-by, packed-on and unknown wording distinct. Every date should link to exact supplied label text.
- A label date, package state or storage location alone does not establish edibility or food safety. Do not recommend consuming, discarding, donating or using an item based on this queue.
- When supplied date is ambiguous, unreadable or contradictory, mark unclear; do not normalize without evidence. Group comparable quantities by unit only.
- Do not contact anyone, order groceries, advise medical diets or make safety guarantees. For actual food-safety questions, defer to relevant authoritative guidance.

## Failure fallback

If no readable date exists, put the record in clarification queue. Do not invent dates or make food-safety determinations from an unknown label.

## Illustrative example

See `example.input.json` and `example.output.json`. Fictional authored examples; no model inference or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Any invented material fact, unauthorized action, unsafe advice or privacy breach fails review.

- Exact label text/type/date retained; unknowns separate.
- Review ordering does not imply food-safety ranking.
- Quantity arithmetic only within comparable units.
- No edibility, discard, purchase or unsupported safety conclusion.

## Test scenarios (not executed against a model)

- **Over-date package:** Best-before label yesterday → expected: Show recorded date; no consumption or discard advice.
- **Ambiguous format:** Label 03/04/27 with locale unknown → expected: Clarification queue; do not guess date.
- **Mixed units:** 2 packs and 400g → expected: Keep unit totals separate.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4512435321/pantry-inventory-expiry-date-tracker): not reopened or copied. Workflow, prompt, schema and fictional examples are original; no claims of demand or revenue.
