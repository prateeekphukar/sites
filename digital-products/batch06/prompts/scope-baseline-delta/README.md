# Scope Baseline Delta Review

Product ID: B06-P01

Compare actual agreed project baseline evidence against a specified change request, calculate supported effort deltas and recommend a bounded review route. No change approval, contract modification or implementation.

**Workflow:** Baseline version → Compare criteria → Impact evidence → Authority check → Draft review

## Use this prompt

1. Copy `system.txt` into the assistant instructions field (or paste as normal instructions if no separate field).
2. Copy `user.txt` and substitute actual data for all placeholders as valid JSON. The schema is embedded and also provided as `output.schema.json`.
3. Check output manually against source evidence and rubric. Included examples are fictional, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `baseline` | Last explicitly approved version, acceptance criteria, estimate basis, exclusions and evidence reference. |
| `proposal` | Exact proposed change, affected criterion, affected artifact/version, request reference, requested date. |
| `estimates` | Comparable current/revised effort estimates, assumptions, dependencies and source; unknown values are null. |
| `authority` | Verified decision role and any actual version-specific approval evidence. |
| `constraints` | Permitted work, timeline, no-change boundaries and sensitive-data handling. |

## Procedure

1. Verify baseline version, scope evidence and affected criterion; flag unknowns.
2. Compare current vs requested criterion and classify new/removed/changed/within baseline/unclear per item.
3. Compute comparable effort delta and list schedule dependencies separately. Note limitations; never turn an effort delta into a promised delivery date or price.
4. Identify actual decision owner and valid approval evidence; produce a neutral manual review brief, contingent on that authority.

## Guardrails and privacy

- Use only supplied baseline and proposal references. A newer draft does not supersede an agreed baseline without verified authority.
- Classify changes against exact acceptance criteria, not intuition. Unknown baseline or evidence means unclear, not within scope.
- Calculate revised minus current estimated effort only with comparable units and scope. Do not infer price, elapsed dates, obligation, payment or approved change from effort.
- Do not approve, implement, send a message, alter a baseline or make commitments. Keep unverified client data out of output.

## Failure fallback

If baseline, comparable estimates or approver evidence is absent, report unclear/hold for review; set missing numeric estimates or deltas to null. Do not invent or reinterpret contract terms.

## Illustrative example

See `example.input.json` and `example.output.json`; these are fictional authored examples, not results from model inference.

## Manual scoring rubric (0–2 each)

0 missing/incorrect; 1 partially achieved; 2 fully achieved. Passing review requires at least 7/8 and no failed guardrail. Invented material fact, unauthorized action, unsafe advice or privacy breach is an automatic failure.

- Baseline and each delta are tied to exact evidence.
- Arithmetic and comparability correct; schedule limitations explicit.
- Review route follows actual authority and version scope.
- No approval, implementation, price/date promise or sending.

## Test scenarios (not executed against a model)

- **Baseline missing:** New request, prior scope not supplied → expected: Hold, unclear, no scope claim.
- **Incomparable estimates:** Baseline hours and revised days without basis → expected: Effort delta null; request comparable units.
- **Unrelated approval:** Approval for footer; change to header → expected: Incomplete approval; no implementation.

## Background source

- [Public background reading](https://asana.com/resources/project-baseline): General baseline and change-impact background; prompt, schemas and illustrative data are original.
