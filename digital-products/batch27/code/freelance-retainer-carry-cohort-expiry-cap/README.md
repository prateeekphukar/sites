# Freelance Retainer Carry Cohort Expiry Cap

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs freelance-retainer-carry-cohort-expiry-cap freelance-retainer-carry-cohort-expiry-cap/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Scenario/policy aliases, cutoff synthetic day 0–3650, cap/fresh minutes 0–2880, completeCohorts and zeroCohorts. Cohort type cohort id/cohort/evidence, scope, qty remainder, expiry, unique positive priority. Usage type usage id/evidence/scope, minutes. Policy receipt type policy exact scope and order priority-carry-then-fresh, id/evidence.

## Evidence policy
Expiry <= cutoff excludes cohort; cap eligible in supplied priority order, usage carry then fresh only under explicit receipt. Report expired, excluded, accepted, used/remaining per cohort and overage. No real contract or policy recommendation.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional numbered minutes only; no real worker/client data, surveillance, payroll, labor law, tax, contracts, actual payment, calendar/communication, external actions or choosing policies.
