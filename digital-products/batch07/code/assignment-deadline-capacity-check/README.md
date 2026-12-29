# Deadline Capacity Check

**Use case:** Student planning and study scheduling. Clip non-overlapping explicit study windows to the as-of and deadline bounds; compare usable minutes to remaining effort.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs assignment-deadline-capacity-check assignment-deadline-capacity-check/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
asOf, deadline and slot start/end as ISO timestamps with Z or explicit numerical offset; remainingMinutes integer; slots with unique id.

## Behavior
No inferred free time. Each clipped slot rounds down to whole minutes; touching slots are accepted, overlapping ones rejected.

## Review and limits
Estimate remaining time yourself. Time capacity does not prove readiness or completion. No network access, actual external actions, or file modification by the utility. All examples synthetic.

![Workflow diagram](diagram.svg)
