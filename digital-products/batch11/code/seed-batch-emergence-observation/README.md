# Seed batch emergence observation

**Use case:** Record a dated cumulative emergence count against a known planting count and explicit cutoff without adding repeated observations together.

## Run locally

Node.js 18+, no external dependencies. Keep this folder with batch-level common.mjs, run.mjs and test.mjs. From the code directory:

```sh
node run.mjs seed-batch-emergence-observation seed-batch-emergence-observation/sample.json
node --test test.mjs
```

Copy the sample into your own local JSON file, replace fictional aliases with private inputs and run the explicit file path. Module exports pure `run(input)`; JSON written to stdout, malformed types/dates/timezones rejected with nonzero exit. Input limited to 1 MB and arrays to 500 records. IDs trimmed, exact, case-sensitive; IDs up to 80 chars and evidence aliases up to 200. Timestamps accept ISO date/time (minutes, optional seconds) with Z or explicit offset. No external APIs or file modification. Full actual sample CLI compared against independently specified expected.json.

## Input records

`cutoff` explicit ISO timestamp; `batches[]` batchId, planted integer 0–1,000,000 or null, startedAt timestamp or null, evidence nonblank alias or null. `observations[]` observationId, batchId, at timestamp or null, cumulative integer 0–1,000,000 or null, evidence alias or null.

## Review decisions

Group by exact batch ID. Review as-of cutoff; time-sort observations up to and including cutoff, list future observations separately. Cumulative means total ever recorded as emerged, not the current number visible: each subsequent record must not decrease or exceed planted count. Take latest cumulative count, never add sequential totals. Unique IDs/evidence, known count/start and evidence, no observations before start, no same-time ambiguity or decreasing cumulative total. Held batch has null count and percentage; zero planted denominator null. Unknown-batch observations flagged separately. Do not interpret occurrence percentage as germination/viability testing or prediction.

## Worked sample

A planted 10, sequential observed 2 then 6 (latest 6, 60%); future 9 excluded. B count 9 > 8 held; C decreasing 8 to 7 held; D no observation held; E planted 0 and observed 0 produces null percentage.

## Limits and privacy

Synthetic examples only. Use supplied non-sensitive aliases, no addresses, contact information, keys, animal-health data or private account credentials. This program checks record completeness and arithmetic only, no recommendations involving animal feeding/health/medication or plant treatments, no hazardous materials or safety claims, physical inspection, purchase, charge or external account actions. A held record requires manual verification. A zero denominator is never a positive percentage. This format has its own explicit IDs and scope; check guide before comparing other platform outputs.

![Review workflow](diagram.svg)
