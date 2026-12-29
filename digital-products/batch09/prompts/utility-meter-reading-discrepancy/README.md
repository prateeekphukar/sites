# Utility Meter Reading Discrepancy Review

Product ID: B09-P05

Compare an observed start/end meter reading pair against reported interval usage for exactly matching meter, unit and interval; flag data discrepancies under user-provided tolerance, not bill or tariff conclusions.

**Text workflow diagram:** Validate meter → Match interval → Compare usage → Hold anomalies

## Use this prompt

1. Copy `system.txt` to the system or instructions field (or paste as normal instruction if unavailable).
2. Copy `user.txt` and replace the quoted placeholders with actual valid JSON values using the input example structure. Supply the full output schema. Review every output against evidence; do not use the response as authorization to act.
3. Verify counts and all claims yourself; the sample pair is authored, not actual model inference. The test scenarios are prepared for manual review, not executed model tests.

## Variables

| Variable | What to supply |
|---|---|
| `snapshot` | Review alias, as-of, source completeness, explicit timestamps and units. |
| `rows` | Unique interval row ref with meter alias, unit, interval start/end offset, observed reading values and evidence with actual/estimated status and exact meter/unit/timestamps; reported usage plus its meter/unit/interval and evidence. |
| `tolerances` | Nonnegative user-supplied absolute tolerance per unit, in that unit. No conversion or inferred tolerance. |
| `review_scope` | Data comparison only, no bill amount, rate, legal, safety or financial determination. |

## Procedure

1. Validate snapshot, exact interval and explicit timestamps; normalize offsets, check supplied vocabulary of units and tolerance, as-of and evidence. Group canonical interval identity by meter/unit/exact start/end and identify duplicate/overlap ambiguity before comparing.
2. For each interval confirm both actual measured readings refer to meter and unit and boundary times, report matches these boundaries with evidence, values are finite nonnegative and end >= start. Hold reset/rollover/estimated/unknown and missing evidence; keep signed and absolute difference null if comparison not supported.
3. For validated interval compute observed delta, signed difference and abs difference using supplied decimal precision (no arbitrary rounding before threshold), compare to exact same-unit tolerance. Report within_tolerance or discrepancy and reason/refs.
4. Report distinct interval counts; never sum different meters or units. For held or discrepancy items list minimal user-reviewed evidence checks. No financial or cause determination.

## Guardrails and privacy

- Same exact meter ID, declared unit and start/end period for both observations and reported usage; compare timestamps by explicit offsets, not labels. Never combine gallons and litres or different meters, infer conversions or prorate.
- Require distinct unique interval keys (meter/unit/start/end) and source row refs; flag duplicate/conflicting intervals and reused ambiguous evidence. Consecutive intervals may share a boundary reading only if exact meter/unit/time/value and evidence all agree. Hold overlapping non-identical intervals if scope ambiguous. Missing, estimated, rollover/reset, negative, nonfinite or invalid readings held.
- For validated actual pair, observed delta=end-start; signed difference=observed delta-reported usage; absolute difference compared with supplied tolerance. Within if absolute <= tolerance including equality; otherwise discrepancy. Missing/negative tolerance or reported usage invalid = hold. Do not interpret discrepancy as billing error.
- No utility account credentials, addresses, account numbers, price, taxes, tariff/payment action, leak diagnosis, safety, dispute or legal/financial decisions.

## Failure fallback

Unknown meter/unit/interval/tolerance, incomplete source, non-actual reading or reset remains Hold; no guessed conversion, interpolation, tariffs or charge outcome.

## Illustrative example

See `example.input.json` and matching `example.output.json`: synthetic examples only, no actual user data or model runtime. `output.schema.json` defines the exact output keys. For multi-record output, preserve source aliases and separate unknowns from verified results.

## Manual scoring rubric (0–2 each)

0 = absent or wrong; 1 = partly correct; 2 = explicit and correct. Pass only if at least 7/8 and no guardrail fail; invented facts, action/booking claims, privacy breaches or unsafe conclusions automatically fail.

- Exact meter/units/interval evidence and actual-status gates.
- Accurate signed/absolute difference and inclusive tolerance test.
- Reset/duplicates/unknown handled as holds, no mixed-unit total.
- Manual review suggestions and no billing/safety judgments.

## Test scenarios (not executed against a model)

- **Tolerance boundary:** Actual delta 50 kWh, reported usage 48 kWh, tolerance 2 kWh → expected: Within tolerance; signed +2, absolute 2.
- **Reset or rollover:** Actual start 999, end 2, reported 3, matching unit → expected: Hold; no inferred rollover capacity or negative usage.
- **Estimated reading or conflicting refs:** Start reading marked estimated or seen duplicate interval rows with different numbers → expected: Hold whole interval; difference unknown.

## Market context (reference only)

- [Public comparable in parent demand scan](https://www.etsy.com/listing/4340646123/home-utility-usage-tracker-google-sheets): topic/need evidence only, no copying any listings or assets. This instruction set, data and schema are original; demand and revenue not guaranteed.
