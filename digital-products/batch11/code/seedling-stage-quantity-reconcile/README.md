# Seedling stage quantity reconcile

**Use case:** Compare a stage-count opening ledger, evidenced transfers/losses and a cutoff-date snapshot while explicitly preserving quantity splits.

## Run locally

Node.js 18+, no external dependencies. Keep this folder with batch-level common.mjs, run.mjs and test.mjs. From the code directory:

```sh
node run.mjs seedling-stage-quantity-reconcile seedling-stage-quantity-reconcile/sample.json
node --test test.mjs
```

Copy the sample into your own local JSON file, replace fictional aliases with private inputs and run the explicit file path. Module exports pure `run(input)`; JSON written to stdout, malformed types/dates/timezones rejected with nonzero exit. Input limited to 1 MB and arrays to 500 records. IDs trimmed, exact, case-sensitive; IDs up to 80 chars and evidence aliases up to 200. Timestamps accept ISO date/time (minutes, optional seconds) with Z or explicit offset. No external APIs or file modification. Full actual sample CLI compared against independently specified expected.json.

## Input records

`openingAt` and `cutoff` explicit ISO, opening < cutoff. `opening[]` batchId, stage, quantity integer 0–1,000,000 or null, evidence alias. List every valid stage including zero-count stages. `events[]` eventId, batchId, from stage, to stage or null, kind transfer/loss/unknown, quantity integer 0–1,000,000 or null, at timestamp or null, evidence alias. `snapshots[]` batchId, stage, quantity integer or null, at timestamp or null, evidence alias.

## Review decisions

Use one opening and one exact-cutoff snapshot per known stage. Treat all quantities as counts of seedlings (no conversion). Process unique evidenced positive transfer/loss events strictly after opening and at/before cutoff; transfer decrements from and adds identical count to another known stage, loss decrements from with null destination. Split using separately identified chronologically ordered transfers. Same-time events held rather than assume order, missing evidence, duplicate IDs/references, unknown times or negative intermediate stock hold entire batch. Future excluded separately. Do not infer losses from snapshot differences. Compare expected and recorded snapshot only when ledger evidence valid; hold mismatches. Unmatched batch events/snapshots listed.

## Worked sample

A opens tray10, pot0, gift0. Transfer 4 to pot and 2 to gift, recorded pot loss1, expected 4/3/2 matches observed; 9 + 1 recorded loss = 10. B transfer4 with 3 source held; C expected 3 vs observed4 held. Future transfer excluded.

## Limits and privacy

Synthetic examples only. Use supplied non-sensitive aliases, no addresses, contact information, keys, animal-health data or private account credentials. This program checks record completeness and arithmetic only, no recommendations involving animal feeding/health/medication or plant treatments, no hazardous materials or safety claims, physical inspection, purchase, charge or external account actions. A held record requires manual verification. A zero denominator is never a positive percentage. This format has its own explicit IDs and scope; check guide before comparing other platform outputs.

![Review workflow](diagram.svg)
