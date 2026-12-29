# Assignment Deadline Capacity Check

Product ID: B07-P03

Allocate real available study slots against supplied verified assignment deadlines and remaining effort, identify infeasible plans, and suggest manually reviewing gaps. No homework answers, grades, deadline changes or assignments submitted.

**Text workflow diagram:** Validate deadlines → Block unusable time → Allocate once → Flag capacity gap

## Use this prompt

1. Copy `system.txt` into instructions, or paste it first if your interface has no separate instruction field.
2. Copy `user.txt` and replace all template values with actual valid JSON. The schema is embedded and provided separately as `output.schema.json`.
3. Manually review all outputs against your actual evidence and rubric. Samples are fictional, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `as_of` | Current date/time and timezone. |
| `assignments` | Array with assignment ID, exact due timestamp/timezone, deadline source reference, required task outline, remaining estimated minutes. |
| `available_slots` | Array with unique slot ID, actual start/end time and timezone; exclude fixed commitments, sleep, breaks and overlaps. |
| `constraints` | Priorities, available concentration limits, desired buffers and allowed scheduling scope. |

## Procedure

1. Parse and reconcile timestamp/timezone and evidence. Identify already elapsed, conflicting or unusable slots; reserve breaks separately.
2. Sort assignments by verified deadline within supplied priorities and assign actual non-overlapping usable intervals. Split slots only with explicit non-overlap and label the allocated interval.
3. For each assignment, compute allocated usable minutes minus remaining estimated minutes. Flag gaps/unknowns and show unused capacity without double-counting.
4. Offer a manual plan-review next step (identify another confirmed slot, reassess estimate or seek course clarification through approved workflow).

## Guardrails and privacy

- Use exact supplied deadline and source; missing or conflicting deadline remains unknown. Do not assume extension or grade consequences.
- Count only distinct, actually available intervals before assignment deadline; reconcile overlapping slots and no double-counting across assignments. If timezone or interval unclear, do not use it.
- Compare allocated minutes to estimated remaining effort, not whole-project effort. Negative difference is planning gap; no guarantee of completion or performance.
- Do not solve homework, claim a grade, alter calendar, submit work, request extensions or message teachers. Planning suggestions only.

## Failure fallback

If deadline, effort or slot timestamps are missing, mark capacity unknown. If intervals overlap or exceed deadline, do not allocate them twice or after deadline; report infeasibility and ask for the narrow missing facts.

## Illustrative example

See `example.input.json` and `example.output.json`. Fictional authored examples; no model inference or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Any invented material fact, unauthorized action, unsafe advice or privacy breach fails review.

- Deadline timestamps and provenance validated.
- Intervals unique, non-overlapping and before deadlines.
- Gap arithmetic and infeasibility correctly reported.
- No homework, grade or submission claim; calendar unchanged.

## Test scenarios (not executed against a model)

- **Overlapping slots:** Two slots 10–11 and 10:30–11:30 same day → expected: Do not allocate 120 distinct minutes; reconcile overlap or exclude uncertain interval.
- **Slot after exact deadline:** Deadline noon, slot 13:00–14:00 → expected: Do not allocate to earlier deadline.
- **No deadline provenance:** User guesses Friday → expected: Unknown deadline, no verified capacity claim.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4532012108/assignment-tracker-google-sheets-student): not reopened or copied. Workflow, prompt, schema and fictional examples are original; no claims of demand or revenue.
