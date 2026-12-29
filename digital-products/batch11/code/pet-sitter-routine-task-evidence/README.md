# Pet-sitter routine task evidence

**Use case:** Review completion records for supplied owner-defined nonmedical tasks in explicit care windows; no medical or care decisions.

## Run locally

Node.js 18+, no external dependencies. Keep this folder with batch-level common.mjs, run.mjs and test.mjs. From the code directory:

```sh
node run.mjs pet-sitter-routine-task-evidence pet-sitter-routine-task-evidence/sample.json
node --test test.mjs
```

Copy the sample into your own local JSON file, replace fictional aliases with private inputs and run the explicit file path. Module exports pure `run(input)`; JSON written to stdout, malformed types/dates/timezones rejected with nonzero exit. Input limited to 1 MB and arrays to 500 records. IDs trimmed, exact, case-sensitive; IDs up to 80 chars and evidence aliases up to 200. Timestamps accept ISO date/time (minutes, optional seconds) with Z or explicit offset. No external APIs or file modification. Full actual sample CLI compared against independently specified expected.json.

## Input records

`cutoff` ISO timestamp. `tasks[]`: taskId, petId synthetic alias, windowId, routine type check-in-note/play-record/tidy-record/owner-defined-nonmedical, start and end ISO timestamps, instructionRef alias or null. `records[]`: recordId, taskId, petId, windowId, state completed/not-completed/unknown, at timestamp or null, evidence alias or null.

## Review decisions

Require distinct task definition and one completion record with exact pet/window identifiers, owner instruction reference and completion evidence. Window is half-open [start,end) and record must also be at/before cutoff. Missing task due at cutoff (window ended) is held; absent record before window due is not-yet-due rather than a failure. Duplicate task IDs held, due denominator conservatively includes duplicate if any definition ended by cutoff. Duplicate record IDs/evidence, wrong window, chronology or unknown completion hold. Distinct due task IDs only; zero denominator null. Unknown task records separate. Never infer care quality, animal health, medication administration or any recommended routine.

## Worked sample

A record 15:00+05:30 = 09:30Z inside its supplied window matched. B exact end 10:00 excluded; C wrong window; D missing evidence; E future not yet due; F due record absent. 1/5 due completion records evidenced (20%).

## Limits and privacy

Synthetic examples only. Use supplied non-sensitive aliases, no addresses, contact information, keys, animal-health data or private account credentials. This program checks record completeness and arithmetic only, no recommendations involving animal feeding/health/medication or plant treatments, no hazardous materials or safety claims, physical inspection, purchase, charge or external account actions. A held record requires manual verification. A zero denominator is never a positive percentage. This format has its own explicit IDs and scope; check guide before comparing other platform outputs.

![Review workflow](diagram.svg)
