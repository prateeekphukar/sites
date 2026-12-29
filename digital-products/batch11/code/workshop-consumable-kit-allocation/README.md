# Workshop consumable kit allocation

**Use case:** Review paper-craft group consumable allocation quantities against per-kit requirements and shared stock pools, without reserving or purchasing any supplies.

## Run locally

Node.js 18+, no external dependencies. Keep this folder with batch-level common.mjs, run.mjs and test.mjs. From the code directory:

```sh
node run.mjs workshop-consumable-kit-allocation workshop-consumable-kit-allocation/sample.json
node --test test.mjs
```

Copy the sample into your own local JSON file, replace fictional aliases with private inputs and run the explicit file path. Module exports pure `run(input)`; JSON written to stdout, malformed types/dates/timezones rejected with nonzero exit. Input limited to 1 MB and arrays to 500 records. IDs trimmed, exact, case-sensitive; IDs up to 80 chars and evidence aliases up to 200. Timestamps accept ISO date/time (minutes, optional seconds) with Z or explicit offset. No external APIs or file modification. Full actual sample CLI compared against independently specified expected.json.

## Input records

`demands[]`: groupId, version, kits integer 0–100,000 or null. `requirements[]`: version, componentId, unit, perKit integer 0–100,000 or null, evidence alias. `stock[]`: componentId, unit, available integer 0–10,000,000,000 or null, evidence alias. `allocations[]`: allocationId, groupId, version, componentId, unit, quantity integer 0–10,000,000,000 or null, evidence alias.

## Review decisions

Multiply known unique kits × per-kit quantity using exact version/component requirement; no rounding or unit conversion. Validate all allocations against a unique evidenced stock component and matching unit, group version, registered requirement and quantities. Duplicate IDs/references, mismatched unit/version or total allocated exceeding stock hold entire affected shared pool and every demanding group, not just last row. Compare valid total allocated with required count per component; missing allocations are 0 recorded allocations, not actual consumption. Missing BOM, invalid/duplicate group or stray component holds. Positive allocation against zero available stock is overallocated. Count distinct group IDs, undefined empty ratio null. This only reviews planning records, no physical availability guarantee.

## Worked sample

A version V1 2 kits×2 cards=4 against allocated4 stock5 matches. B/C need 6+4 paper, shared stock8, both held. D needs3 labels allocated2 short. 1/4 planned groups matched.

## Limits and privacy

Synthetic examples only. Use supplied non-sensitive aliases, no addresses, contact information, keys, animal-health data or private account credentials. This program checks record completeness and arithmetic only, no recommendations involving animal feeding/health/medication or plant treatments, no hazardous materials or safety claims, physical inspection, purchase, charge or external account actions. A held record requires manual verification. A zero denominator is never a positive percentage. This format has its own explicit IDs and scope; check guide before comparing other platform outputs.

![Review workflow](diagram.svg)
