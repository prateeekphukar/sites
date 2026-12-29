# Pantry Label Review Queue

**Use case:** Household pantry inventory. Order positive-quantity items by supplied label date; isolate unknown dates and label types.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs pantry-use-first-review pantry-use-first-review/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
asOf YYYY-MM-DD; items[] with unique id, name, quantity (numeric ≥0), unit, labelType (best-before/use-by/other/unknown), labelDate (YYYY-MM-DD or null).

## Behavior
No unit conversions or age/safety claims. Equal dates sort by ID, and empty stock is listed separately.

## Review and limits
Recorded label dates are not safety judgments; physically inspect and obtain appropriate guidance separately. No network access, actual external actions, or file modification by the utility. All examples synthetic.

![Workflow diagram](diagram.svg)
