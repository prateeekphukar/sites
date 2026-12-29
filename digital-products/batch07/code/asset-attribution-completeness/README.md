# Asset Attribution Completeness

**Use case:** Creators preparing asset credit ledgers. Map supplied asset IDs to placements and compare exact supplied credit text with recorded rendered credit.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs asset-attribution-completeness asset-attribution-completeness/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
assets[] unique id and optional title, creator, source, creditText; uses[] unique id, assetId, placement, renderedCredit.

## Behavior
No source fetching or inference of credit requirements. Missing, unmapped or mismatched credit holds review; unused IDs are reported.

## Review and limits
A matching credit is not evidence of license permission; separately check scope. No network access, actual external actions, or file modification by the utility. All examples synthetic.

![Workflow diagram](diagram.svg)
