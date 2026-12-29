# Subtitle localization cue mapping coverage

**Use case:** Check strict one-to-one human-supplied mapping of source and target cue inventory IDs at specified versions, without translating content.

## Run locally

Node.js 18+, no package dependencies. Keep kit with the shared common.mjs/run.mjs/test.mjs. From batch13/code:

```sh
node run.mjs subtitle-localization-cue-mapping-coverage subtitle-localization-cue-mapping-coverage/sample.json
node --test test.mjs
```

Copy sample JSON into your own private local file. Use non-sensitive aliases only. Pure module exports `run(input)`, JSON stdout; malformed shapes or invalid numeric types rejected with nonzero exit. Explicit input ≤1 MB, arrays ≤500, trimmed exact case-sensitive IDs ≤80 chars, evidence aliases ≤200. Explicit null means unknown where permitted. No file inspection or modification; tested actual CLI against independently authored full expected.json.

## Input contract

`sourceVersion`, `targetVersion`: exact version labels. `source[]`: cueId, version, required boolean, reference alias. `target[]`: cueId, version, reference alias. `mappings[]`: mappingId, sourceCueId, targetCueId, sourceVersion, targetVersion, reference (human mapping evidence alias).

## Decision logic

One unique source and target inventory row at declared version, one mapping from source and one mapping to target, matching exact version labels and explicit independent reference. Splits, merges, duplicated mappings/refs, wrong versions, absent inventories or missing reference hold. Do not assume mappings by ordering or timestamps. Optional sources excluded from required source distinct-key denominator; ambiguous duplicate source conservatively included once and held. Report required ratio, target status (mapped, held mapping, held invalid inventory, or unmapped orphan), unknown source/target mapping IDs separately. No text or translation quality assessment.

## Worked sample

A→1 recorded. B→2 and3 split, C→3 merges, D optional wrong source version; E absent. 1/4 required =25%; target6 orphan, unknown source mapping separate.

## Limits and confidentiality

Only arithmetic/evidence review of supplied metadata, not actual inspection of artwork, media, audio, transcripts or documents. No guarantee of quality, rights, printer requirements, language accuracy, audio synchronization or compliance. No media conversion, transformation, download or external action. Use only fictional public examples and private authorized working records.

![Original workflow diagram](diagram.svg)
