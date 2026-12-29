# Pet-sitter supply handoff readiness

**Use case:** Compare owner-listed nonmedical supplies with specifically logged received quantities before a defined care window using supplied units and evidence.

## Run locally

Node.js 18+, no external dependencies. Keep this folder with batch-level common.mjs, run.mjs and test.mjs. From the code directory:

```sh
node run.mjs pet-sitter-supply-handoff-readiness pet-sitter-supply-handoff-readiness/sample.json
node --test test.mjs
```

Copy the sample into your own local JSON file, replace fictional aliases with private inputs and run the explicit file path. Module exports pure `run(input)`; JSON written to stdout, malformed types/dates/timezones rejected with nonzero exit. Input limited to 1 MB and arrays to 500 records. IDs trimmed, exact, case-sensitive; IDs up to 80 chars and evidence aliases up to 200. Timestamps accept ISO date/time (minutes, optional seconds) with Z or explicit offset. No external APIs or file modification. Full actual sample CLI compared against independently specified expected.json.

## Input records

`cutoff` ISO timestamp. `windows[]` windowId, petId alias, start/end ISO timestamps. `required[]` windowId, supplyId, unit exact text, quantity integer 0–1,000,000 or null, instructionRef alias or null. `received[]` recordId, windowId, supplyId, unit, quantity integer or null, at timestamp or null, state received/unknown/missing, evidence alias or null.

## Review decisions

Group exact (windowId,supplyId) requirements; require one window and requirement, explicit owner reference and matching units. Partial receipt lines must be distinct IDs/evidence and represent additive deliveries (not repeated inventories), state received, valid known quantities and timestamp ≤ cutoff and ≤ window start. Sum only valid lines; hold missing receipt even if requirement zero (explicit evidence needed), short/excess, duplicate references, unit mismatch, late/future or incomplete data. Window matches only if its nonempty supplied requirements all match and there are no unexpected supply records for that window. Unknown windows/supplies reported; no actual physical readiness guarantee.

## Worked sample

W1 toy 1+1 receipts = 2 and towel2 exact → known requirements matched. W2 bag2 vs3 and blanket after care starts held; W3 no listed supplies is hold, not readiness. Unknown receipt listed separately.

## Limits and privacy

Synthetic examples only. Use supplied non-sensitive aliases, no addresses, contact information, keys, animal-health data or private account credentials. This program checks record completeness and arithmetic only, no recommendations involving animal feeding/health/medication or plant treatments, no hazardous materials or safety claims, physical inspection, purchase, charge or external account actions. A held record requires manual verification. A zero denominator is never a positive percentage. This format has its own explicit IDs and scope; check guide before comparing other platform outputs.

![Review workflow](diagram.svg)
