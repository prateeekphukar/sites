# Workshop kit component completeness

**Use case:** Review individually assembled paper-craft kits against their exact supplied BOM revision, distinct from forward stock allocation.

## Run locally

Node.js 18+, no external dependencies. Keep this folder with batch-level common.mjs, run.mjs and test.mjs. From the code directory:

```sh
node run.mjs workshop-kit-component-completeness workshop-kit-component-completeness/sample.json
node --test test.mjs
```

Copy the sample into your own local JSON file, replace fictional aliases with private inputs and run the explicit file path. Module exports pure `run(input)`; JSON written to stdout, malformed types/dates/timezones rejected with nonzero exit. Input limited to 1 MB and arrays to 500 records. IDs trimmed, exact, case-sensitive; IDs up to 80 chars and evidence aliases up to 200. Timestamps accept ISO date/time (minutes, optional seconds) with Z or explicit offset. No external APIs or file modification. Full actual sample CLI compared against independently specified expected.json.

## Input records

`bom[]`: version, componentId, unit, quantity integer 0–100,000 or null, evidence alias. `kits[]`: kitId and version. `observations[]`: recordId, kitId, version, componentId, unit, quantity integer or null, state counted/unknown, evidence alias or null.

## Review decisions

One exact BOM requirement per version/component and one unique kit ID. For every required component, require exactly one complete observation with exact kit revision and unit, count and evidence. Duplicate observations/evidence, missing/unknown count, shortage or excess hold entire kit. Do not aggregate repeated inventory snapshots or infer absent counts as zero. Extra component or unknown BOM holds whole kit even if all other component counts matched. Unmatched observations listed separately. Ratio uses distinct supplied kit IDs; no kits means null. BOM completeness is only against the supplied known component list, not safety or condition.

## Worked sample

A V1 cards2 and label1 counted match. B same counts plus extra item held. C uses wrong revision and misses label → held. D missing V2 BOM held; one orphan observation. 1/4 known BOM kits matched.

## Limits and privacy

Synthetic examples only. Use supplied non-sensitive aliases, no addresses, contact information, keys, animal-health data or private account credentials. This program checks record completeness and arithmetic only, no recommendations involving animal feeding/health/medication or plant treatments, no hazardous materials or safety claims, physical inspection, purchase, charge or external account actions. A held record requires manual verification. A zero denominator is never a positive percentage. This format has its own explicit IDs and scope; check guide before comparing other platform outputs.

![Review workflow](diagram.svg)
