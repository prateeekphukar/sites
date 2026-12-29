# Utility Meter Reading Discrepancy

**Use case:** Compare metered usage observations against an entered reported period without recalculating a utility bill.

## Run
From this batch's code directory (Node.js 18+):

`node run.mjs utility-meter-reading-discrepancy utility-meter-reading-discrepancy/sample.json`

Copy sample.json into a separate file; replace synthetic aliases and values with private inputs. Module exports `run(input)`, returning an object without side effects. JSON stdout/nonzero error for malformed input. Expected sample results are independently specified in expected.json. Run all tests: `node --test test.mjs`.

## Input
**readings[]**: readingId, meterId, unit, day YYYY-MM-DD, value nullable nonnegative safe integer (max 10¹²), kind actual / estimated / unknown. **reports[]**: reportId, meterId, unit, startDay/endDay YYYY-MM-DD, reportedUsage nullable nonnegative integer, tolerance nonnegative integer. Choose common smallest unit (e.g. Wh rather than fractional kWh, L rather than fractional cubic meters), and convert externally consistently before importing; no implicit conversions.

IDs exact trimmed and case-sensitive; capped arrays and validated input. Malformed fields reject input; explicitly missing data uses null as specified. Inputs are supplied records, not verified physical facts.

## Decision logic
Look up single actual-known boundary observations with exact meter/unit/date; duplicate IDs/periods/boundary observations, estimates, unknown usage, invalid date order and negative change (possible rollover/reset) hold. Signed delta = end − start − entered reported usage; abs(delta) > tolerance => discrepancy-review, inclusive tolerance boundary is within-entered-tolerance. Distinct units/meters never aggregated. This does not detect all possible intra-period resets, validate readings or tariff rates, calculate amount due, or advise on legal/financial disputes.

## Worked example and interpretation
Sample M1 1600−1000=600; entered 590, tolerance 10 => within entered tolerance. M2 700−400=300 vs reported 340 => −40 review. M3 falls from 900 to 100 and is held; M4 estimated boundary held; unit mismatch held. Review original reading dates and meter evidence privately.

No network access, account action, file modification, purchase, contact or external system updates. Keep real inputs and outputs private. Synthetic examples only.

![Review diagram](diagram.svg)
