# Vehicle Full Fill Interval Fuel Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs vehicle-full-fill-interval-fuel-evidence vehicle-full-fill-interval-fuel-evidence/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Version, distance unit km/mi and integer volume unit mL, L-milli (thousandth L) or gal-milli (thousandth gallon). Interval type interval has id/interval/vehicle/evidence, exact version/units, opening/closing fill IDs, completeRecords true. Fill type fill has id/evidence, same interval/vehicle/version/units, full or partial state, positive integer volume, nonnegative integer odometer, offset timestamp.

## Evidence policy
Opening fuel excluded; closing plus intermediate partial volumes included only after all records validate. Distinct full anchors, strictly ordered times, nondecreasing distance, positive span, evidence and completeness affirmation required. Overlapping intervals for the same vehicle are held, not combined. For v1 each anchor alias must belong to exactly one interval, so sharing the closing/opening anchor between adjacent intervals is explicitly unsupported and held. Unidentified or extra observations hold aggregate status even if a known interval has a complete ratio; such a ratio is confined to known records and is not a complete multi-interval statement. Ratio volume per distance in supplied units; not an efficiency recommendation. No driving, maintenance, payment or tax advice.

Review all held and extra records. Missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected artwork or content, credentials, external calls or account changes.
